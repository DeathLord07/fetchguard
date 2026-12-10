"""HTTP downloader with streaming, timeouts, and safety controls."""

from __future__ import annotations

import os
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from typing import TYPE_CHECKING, Any, Dict, Optional, Tuple

if TYPE_CHECKING:
    from fetchguard.models import CheckReport

# Default configuration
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
    if parsed.port is not None:
        hostname = f"{hostname}:{parsed.port}"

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


def _stream_to_tempfile(
    url: str,
    output_path: Optional[str] = None,
    max_size: int = DEFAULT_MAX_SIZE,
) -> Tuple[str, Dict[str, Any]]:
    """Stream an HTTP response to a temporary file."""
    metadata: Dict[str, Any] = {
        "final_url": _sanitize_url(url),
        "redirect_chain": [],
        "status_code": None,
        "content_length": None,
        "sanitized_final_url": _sanitize_url(url),
    }

    final_path = output_path
    if final_path is None:
        fd, final_path = tempfile.mkstemp(suffix=".download", prefix="fetchguard_")
        os.close(fd)
        metadata["temp_file"] = True
    else:
        metadata["temp_file"] = False

    try:
        request = urllib.request.Request(url)
        timeout = max(DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT)
        try:
            response = urllib.request.urlopen(request, timeout=timeout)
            metadata["status_code"] = response.getcode()
        except urllib.error.HTTPError as error:
            metadata["status_code"] = error.code
            raise DownloadError(f"HTTP error: {error.code} {error.reason}")
        except urllib.error.URLError as error:
            raise DownloadError(f"URL error: {error.reason}")
        except OSError as error:
            raise DownloadError(f"OS error: {error}")

        written = 0
        with open(final_path, "wb") as file:
            while True:
                chunk = response.read(65536)
                if not chunk:
                    break
                written += len(chunk)
                if written > max_size:
                    if final_path and not output_path:
                        try:
                            os.unlink(final_path)
                        except OSError:
                            pass
                    raise DownloadSizeError(
                        f"Download exceeded maximum size of {max_size} bytes"
                    )
                file.write(chunk)

        metadata["content_length"] = str(written)
        metadata["bytes_written"] = written

    except DownloadError:
        raise
    except urllib.error.URLError as error:
        if final_path and not output_path:
            try:
                os.unlink(final_path)
            except OSError:
                pass
        raise DownloadError(f"HTTP download error: {error.reason}")
    except Exception as error:
        if final_path and not output_path:
            try:
                os.unlink(final_path)
            except OSError:
                pass
        raise DownloadError(f"Unexpected download error: {error}")

    return final_path, metadata


def fetch(
    url: str,
    output_path: str,
    *,
    sha256: Optional[str] = None,
    connect_timeout: float = DEFAULT_CONNECT_TIMEOUT,
    read_timeout: float = DEFAULT_READ_TIMEOUT,
    max_size: int = DEFAULT_MAX_SIZE,
    overwrite: bool = False,
) -> Tuple[str, CheckReport]:
    """Download a file with optional checksum verification."""
    if not output_path:
        raise DownloadError("Output path is required")

    if os.path.exists(output_path) and not overwrite:
        raise DownloadError(
            f"Destination '{output_path}' already exists. Use --overwrite to replace."
        )

    from fetchguard.models import (
        CheckReport,
        Finding,
        FindingCode,
        FindingStatus,
        ReportResult,
    )

    report = CheckReport(
        operation="fetch",
        file_path=output_path,
        filename_extension=Path(output_path).suffix.lstrip("."),
        result=ReportResult.INCOMPLETE,
    )

    try:
        final_path, download_metadata = _stream_to_tempfile(
            url,
            output_path,
            max_size,
        )

        if sha256:
            try:
                from fetchguard.hashing import verify_digest

                digest_ok = verify_digest(final_path, sha256)
                if not digest_ok:
                    report.findings.append(
                        Finding(
                            code=FindingCode.HASH_MISMATCH,
                            status=FindingStatus.FAIL,
                            message=(
                                f"SHA-256 mismatch: expected {sha256!r}, "
                                "computed different value"
                            ),
                            check_name="integrity-verification",
                        )
                    )
                    report.result = ReportResult.CHECKS_FAILED
                else:
                    report.findings.append(
                        Finding(
                            code=FindingCode.HASH_MATCH,
                            status=FindingStatus.PASS,
                            message="SHA-256 digest verified",
                            check_name="integrity-verification",
                        )
                    )
            except (FileNotFoundError, ValueError) as error:
                report.findings.append(
                    Finding(
                        code=FindingCode.HASH_MISMATCH,
                        status=FindingStatus.FAIL,
                        message=f"Could not verify digest: {error}",
                        check_name="integrity-verification",
                    )
                )
                report.result = ReportResult.CHECKS_FAILED

        report.file_path = final_path
        report.filename_extension = Path(final_path).suffix.lstrip(".")
        report.file_size = download_metadata.get("bytes_written", 0)
        report.download_metadata = download_metadata

        if not sha256:
            report.findings.append(
                Finding(
                    code=FindingCode.INTEGRITY_NOT_VERIFIED,
                    status=FindingStatus.UNKNOWN,
                    message="Integrity not verified: no expected digest supplied",
                    check_name="integrity-verification",
                )
            )
            report.result = ReportResult.INCOMPLETE

        return final_path, report

    except DownloadError as error:
        try:
            if os.path.exists(final_path):
                os.unlink(final_path)
        except OSError:
            pass

        report.findings.append(
            Finding(
                code=FindingCode.INTEGRITY_NOT_VERIFIED,
                status=FindingStatus.FAIL,
                message=f"Download failed: {error}",
                check_name="download",
            )
        )
        report.result = ReportResult.ERROR
        return output_path, report

    except Exception as error:
        try:
            if os.path.exists(final_path):
                os.unlink(final_path)
        except OSError:
            pass

        report.findings.append(
            Finding(
                code=FindingCode.INTEGRITY_NOT_VERIFIED,
                status=FindingStatus.FAIL,
                message=f"Unexpected download error: {error}",
                check_name="download",
            )
        )
        report.result = ReportResult.ERROR
        return output_path, report
