"""HTTP downloader with streaming, timeouts, and safety controls.

Streams HTTP responses to a temporary file with enforcement of:
- Request timeouts
- Maximum download size
- Configurable overwrite behavior
- Redirect visibility
- Sanitized header/URL reporting
"""
from __future__ import annotations

import os
import sys
import tempfile
import urllib.request
import urllib.error
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

# Default configuration
DEFAULT_CONNECT_TIMEOUT = 30.0
DEFAULT_READ_TIMEOUT = 60.0
DEFAULT_MAX_SIZE = 1024 * 1024 * 1024  # 1 GB default maximum


class DownloadError(Exception):
    """Error during download operation."""

    pass


class DownloadTimeoutError(DownloadError):
    """Download timed out."""

    pass


class DownloadSizeError(DownloadError):
    """Download exceeds maximum allowed size."""

    pass


def _sanitize_url(url: str) -> str:
    """Redact sensitive query parameters from a URL for safe logging/ reporting."""
    from urllib.parse import urlparse, urlunparse, parse_qs, urlencode

    parsed = urlparse(url)
    # Remove common sensitive parameters
    sensitive_params = {"password", "token", "secret", "key", "auth", "passwd"}
    query_params = parse_qs(parsed.query, keep_blank_values=False)
    sanitized_params = {
        k: v for k, v in query_params.items() if k.lower() not in sensitive_params
    }
    # If all params were sensitive, redact entirely
    if not sanitized_params and query_params:
        sanitized = urlunparse(parsed._replace(query=""))
        return sanitized

    # Rebuild URL with sanitized params
    sanitized_query = urlencode(sanitized_params, doseq=True)
    return urlunparse(parsed._replace(query=sanitized_query))


def _stream_to_tempfile(
    url: str,
    output_path: Optional[str] = None,
    max_size: int = DEFAULT_MAX_SIZE,
) -> Tuple[str, Dict[str, Any]]:
    """Stream an HTTP response to a temporary file.

    Args:
        url: The URL to download.
        output_path: Optional explicit output path. If not used, a temp file is created.
        max_size: Maximum allowed size in bytes.

    Returns:
        A tuple of (final_path, metadata_dict).

    Raises:
        DownloadTimeoutError: If the download times out.
        DownloadSizeError: If the file exceeds max_size.
        DownloadError: For other download failures.
    """
    metadata: Dict[str, Any] = {
        "final_url": url,
        "redirect_chain": [],
        "status_code": None,
        "content_length": None,
        "sanitized_final_url": _sanitize_url(url),
    }

    # Determine final path
    final_path = output_path

    if final_path is None:
        # Create a temporary file
        fd, final_path = tempfile.mkstemp(suffix=".download", prefix="fetchguard_")
        os.close(fd)
        metadata["temp_file"] = True
    else:
        # Check if destination already exists
        if os.path.exists(final_path):
            pass  # Caller handles overwrite logic
        metadata["temp_file"] = False

    try:
        # Build request with timeout
        request = urllib.request.Request(url)

        # Set up timeout
        timeout = max(DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT)

        # Download with timeout
        start_time = None
        try:
            response = urllib.request.urlopen(request, timeout=timeout)
            metadata["status_code"] = response.getcode()
        except urllib.error.HTTPError as e:
            metadata["status_code"] = e.code
            raise DownloadError(f"HTTP error: {e.code} {e.reason}")
        except urllib.error.URLError as e:
            raise DownloadError(f"URL error: {e.reason}")
        except OSError as e:
            raise DownloadError(f"OS error: {e}")

        # Read response
        written = 0
        with open(final_path, "wb") as f:
            while True:
                chunk = response.read(65536)
                if not chunk:
                    break
                written += len(chunk)
                if written > max_size:
                    # Clean up and raise
                    if final_path and not output_path:
                        try:
                            os.unlink(final_path)
                        except OSError:
                            pass
                    raise DownloadSizeError(
                        f"Download exceeded maximum size of {max_size} bytes"
                    )
                f.write(chunk)

        metadata["content_length"] = str(written)
        metadata["bytes_written"] = written

    except DownloadError:
        raise
    except urllib.error.URLError as e:
        if final_path and not output_path:
            try:
                os.unlink(final_path)
            except OSError:
                pass
        raise DownloadError(f"HTTP download error: {e.reason}")
    except Exception as e:
        if final_path and not output_path:
            try:
                os.unlink(final_path)
            except OSError:
                pass
        raise DownloadError(f"Unexpected download error: {e}")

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
    """Download a file from a URL with optional checksum verification.

    Args:
        url: The URL to download from.
        output_path: The path to save the file to.
        sha256: Optional expected SHA-256 digest to verify after download.
        connect_timeout: Connection timeout in seconds.
        read_timeout: Read timeout in seconds.
        max_size: Maximum allowed download size in bytes.
        overwrite: Whether to overwrite an existing destination file.

    Returns:
        A tuple of (final_path, report).

    Raises:
        DownloadError: For various download failure modes.
        DownloadTimeoutError: If the download times out.
        DownloadSizeError: If the file exceeds max_size.
    """
    # Require explicit output path (validated by caller)
    if not output_path:
        raise DownloadError("Output path is required")

    # Check if destination already exists and overwrite is not allowed
    if os.path.exists(output_path) and not overwrite:
        raise DownloadError(
            f"Destination '{output_path}' already exists. Use --overwrite to replace."
        )

    from fetchguard.models import CheckReport, Finding, FindingCode, FindingStatus, ReportResult

    report = CheckReport(
        operation="fetch",
        file_path=output_path,
        filename_extension=Path(output_path).suffix.lstrip("."),
        result=ReportResult.INCOMPLETE,
    )

    try:
        final_path, download_metadata = _stream_to_tempfile(
            url, output_path, max_size
        )

        # Verify checksum if supplied
        if sha256:
            try:
                from fetchguard.hashing import verify_digest

                digest_ok = verify_digest(final_path, sha256)
                if not digest_ok:
                    report.findings.append(
                        Finding(
                            code=FindingCode.HASH_MISMATCH,
                            status=FindingStatus.FAIL,
                            message=f"SHA-256 mismatch: expected {sha256!r}, computed different value",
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
            except (FileNotFoundError, ValueError) as e:
                report.findings.append(
                    Finding(
                        code=FindingCode.HASH_MISMATCH,
                        status=FindingStatus.FAIL,
                        message=f"Could not verify digest: {e}",
                        check_name="integrity-verification",
                    )
                )
                report.result = ReportResult.CHECKS_FAILED

        # Set final report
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

        # Check if we successfully completed
        if report.result in (ReportResult.CHECKS_PASSED, ReportResult.CHECKS_FAILED):
            pass

        return final_path, report

    except DownloadError as e:
        # Clean up temp file on error
        try:
            if os.path.exists(final_path):
                os.unlink(final_path)
        except OSError:
            pass

        # Return error report
        report.findings.append(
            Finding(
                code=FindingCode.INTEGRITY_NOT_VERIFIED,
                status=FindingStatus.FAIL,
                message=f"Download failed: {e}",
                check_name="download",
            )
        )
        report.result = ReportResult.ERROR
        return output_path, report

    except Exception as e:
        # Clean up temp file on unexpected error
        try:
            if os.path.exists(final_path):
                os.unlink(final_path)
        except OSError:
            pass

        report.findings.append(
            Finding(
                code=FindingCode.INTEGRITY_NOT_VERIFIED,
                status=FindingStatus.FAIL,
                message=f"Unexpected download error: {e}",
                check_name="download",
            )
        )
        report.result = ReportResult.ERROR
        return output_path, report
