"""HTTP downloader with bounded streaming and atomic destination finalization."""

from __future__ import annotations

import hashlib
import os
import stat
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from fetchguard.models import CheckReport

DEFAULT_CONNECT_TIMEOUT = 30.0
DEFAULT_READ_TIMEOUT = 60.0
DEFAULT_MAX_SIZE = 1024 * 1024 * 1024


class DownloadError(Exception):
    """Error during download operation."""


class DownloadTimeoutError(DownloadError):
    """Download timed out."""


class DownloadSizeError(DownloadError):
    """Download exceeds maximum allowed size."""


def _sanitize_url(url: str) -> str:
    """Redact URL user-info and likely credential-bearing query parameters."""
    from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

    parsed = urlparse(url)
    hostname = parsed.hostname or ""
    if ":" in hostname and not hostname.startswith("["):
        hostname = f"[{hostname}]"
    try:
        port = parsed.port
    except ValueError:
        port = None
    if port is not None:
        hostname = f"{hostname}:{port}"

    sensitive_fragments = (
        "password", "passwd", "token", "secret", "auth", "signature",
        "credential", "api_key", "access_key", "private_key",
    )
    sanitized_query = []
    for key, value in parse_qsl(parsed.query, keep_blank_values=True):
        normalized = key.lower().replace("-", "_")
        sensitive = (
            any(fragment in normalized for fragment in sensitive_fragments)
            or normalized.startswith("x_amz_")
            or normalized in {"sig", "key", "code"}
        )
        sanitized_query.append((key, "[REDACTED]" if sensitive else value))

    return urlunparse(
        parsed._replace(
            netloc=hostname,
            query=urlencode(sanitized_query, doseq=True),
            fragment="",
        )
    )


class _NoDowngradeRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Reject HTTPS redirects that would downgrade transport to HTTP."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        old_scheme = urllib.parse.urlsplit(req.full_url).scheme.lower()
        new_scheme = urllib.parse.urlsplit(newurl).scheme.lower()
        if old_scheme == "https" and new_scheme != "https":
            raise DownloadError("refusing HTTPS redirect to a non-HTTPS URL")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _validate_url(url: str) -> None:
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme.lower() != "https":
        raise DownloadError("only HTTPS download URLs are accepted")
    if not parsed.hostname:
        raise DownloadError("download URL must include a hostname")
    if parsed.username is not None or parsed.password is not None:
        raise DownloadError("URL user-info is not accepted; use a credential-free URL")


def _reject_symlink_path(path: Path) -> None:
    """Reject symlinks in existing destination path components."""
    absolute = Path(os.path.abspath(path))
    current = Path(absolute.anchor)
    for part in absolute.parts[1:-1]:
        current = current / part
        try:
            if stat.S_ISLNK(os.lstat(current).st_mode):
                raise DownloadError("destination parent path contains a symlink")
        except FileNotFoundError:
            continue
    try:
        mode = os.lstat(absolute).st_mode
    except FileNotFoundError:
        return
    if stat.S_ISLNK(mode):
        raise DownloadError("destination is a symlink; refusing")
    if not stat.S_ISREG(mode):
        raise DownloadError("destination exists and is not a regular file")


def _stream_to_tempfile(
    url: str,
    output_path: str,
    max_size: int,
    timeout: float,
) -> tuple[str, dict[str, Any]]:
    """Stream a response to a private temporary file beside the destination."""
    destination = Path(os.path.abspath(output_path))
    destination.parent.mkdir(parents=True, exist_ok=True)
    _reject_symlink_path(destination)

    fd, temp_path = tempfile.mkstemp(
        prefix=f".{destination.name}.", suffix=".part", dir=destination.parent
    )
    metadata: dict[str, Any] = {
        "final_url": _sanitize_url(url),
        "redirect_chain": [],
        "status_code": None,
        "content_length": None,
        "sanitized_final_url": _sanitize_url(url),
        "temp_file": False,
    }
    try:
        request = urllib.request.Request(url)
        opener = urllib.request.build_opener(_NoDowngradeRedirectHandler())
        try:
            with opener.open(request, timeout=timeout) as response, os.fdopen(fd, "wb") as output:
                metadata["status_code"] = response.getcode()
                final_url = response.geturl()
                metadata["final_url"] = _sanitize_url(final_url)
                metadata["sanitized_final_url"] = _sanitize_url(final_url)
                if urllib.parse.urlsplit(final_url).scheme.lower() != "https":
                    raise DownloadError("download response did not remain on HTTPS")
                written = 0
                while True:
                    chunk = response.read(65536)
                    if not chunk:
                        break
                    written += len(chunk)
                    if written > max_size:
                        raise DownloadSizeError(
                            f"Download exceeded maximum size of {max_size} bytes"
                        )
                    output.write(chunk)
                output.flush()
                os.fsync(output.fileno())
        except urllib.error.HTTPError as error:
            metadata["status_code"] = error.code
            raise DownloadError(f"HTTP error: {error.code}") from error
        except urllib.error.URLError as error:
            reason = error.reason
            if isinstance(reason, (TimeoutError, OSError)):
                raise DownloadTimeoutError("connection or read timed out") from error
            raise DownloadError(f"URL error: {reason}") from error
        except TimeoutError as error:
            raise DownloadTimeoutError("connection or read timed out") from error

        metadata["content_length"] = str(written)
        metadata["bytes_written"] = written
        return temp_path, metadata
    except Exception:
        try:
            os.close(fd)
        except OSError:
            pass
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise


def fetch(
    url: str,
    output_path: str,
    *,
    sha256: str | None = None,
    connect_timeout: float = DEFAULT_CONNECT_TIMEOUT,
    read_timeout: float = DEFAULT_READ_TIMEOUT,
    max_size: int = DEFAULT_MAX_SIZE,
    overwrite: bool = False,
) -> tuple[str, CheckReport]:
    """Download to a staging file, verify it, then atomically finalize it."""
    from fetchguard.models import (
        CheckReport, Finding, FindingCode, FindingStatus, ReportResult,
    )

    if not output_path:
        raise DownloadError("Output path is required")
    if connect_timeout <= 0 or read_timeout <= 0:
        raise DownloadError("timeouts must be positive")
    if max_size <= 0:
        raise DownloadError("maximum download size must be positive")
    _validate_url(url)

    destination = Path(os.path.abspath(output_path))
    _reject_symlink_path(destination)
    if os.path.lexists(destination) and not overwrite:
        raise DownloadError(
            f"Destination '{output_path}' already exists. Use --overwrite to replace."
        )

    report = CheckReport(
        operation="fetch",
        file_path=str(destination),
        filename_extension=destination.suffix.lstrip("."),
        result=ReportResult.INCOMPLETE,
    )
    temp_path: str | None = None
    try:
        # urllib exposes one socket timeout for connect and reads. Use the stricter
        # configured value until independent phase-aware transport is implemented.
        temp_path, metadata = _stream_to_tempfile(
            url, str(destination), max_size, min(connect_timeout, read_timeout)
        )
        digest = hashlib.sha256()
        with open(temp_path, "rb") as downloaded:
            for chunk in iter(lambda: downloaded.read(65536), b""):
                digest.update(chunk)
        computed = digest.hexdigest()

        if sha256:
            expected = sha256.strip().lower()
            if len(expected) != 64 or any(ch not in "0123456789abcdef" for ch in expected):
                raise DownloadError("expected SHA-256 must be exactly 64 hexadecimal characters")
            report.supplied_digest = expected
            report.computed_digest = computed
            if computed != expected:
                report.findings.append(Finding(
                    code=FindingCode.HASH_MISMATCH,
                    status=FindingStatus.FAIL,
                    message="SHA-256 digest mismatch; destination was not changed",
                    check_name="integrity-verification",
                ))
                report.result = ReportResult.CHECKS_FAILED
                report.download_metadata = metadata
                report.file_size = metadata["bytes_written"]
                os.unlink(temp_path)
                temp_path = None
                return str(destination), report
            report.findings.append(Finding(
                code=FindingCode.HASH_MATCH,
                status=FindingStatus.PASS,
                message="SHA-256 digest verified",
                check_name="integrity-verification",
            ))
            report.result = ReportResult.CHECKS_PASSED
        else:
            report.findings.append(Finding(
                code=FindingCode.INTEGRITY_NOT_VERIFIED,
                status=FindingStatus.UNKNOWN,
                message="Integrity not verified: no expected digest supplied",
                check_name="integrity-verification",
            ))
            report.result = ReportResult.INCOMPLETE

        _reject_symlink_path(destination)
        if os.path.lexists(destination) and not overwrite:
            raise DownloadError("destination appeared during download; refusing to replace")
        os.replace(temp_path, destination)
        temp_path = None
        report.file_path = str(destination)
        report.file_size = metadata["bytes_written"]
        report.hash_algorithm = "sha256"
        report.hash_digest = computed
        report.download_metadata = metadata
        return str(destination), report
    except (DownloadError, DownloadTimeoutError, DownloadSizeError):
        raise
    except OSError as error:
        raise DownloadError(f"download or finalization failed: {error}") from error
    finally:
        if temp_path is not None:
            try:
                os.unlink(temp_path)
            except OSError:
                pass
