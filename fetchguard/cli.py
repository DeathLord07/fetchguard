"""FetchGuard CLI entry point.

Parses arguments, invokes business logic, renders results,
and maps results to exit codes.

Uses Python's built-in argparse module to avoid external dependency
issues while providing a full-featured CLI.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fetchguard.authenticity import (
    AuthenticityError,
    load_keyring,
    verify_file_signature_against_keyring,
)
from fetchguard.checksums import verify_checksum
from fetchguard.downloader import (
    DownloadError,
    DownloadSizeError,
    DownloadTimeoutError,
    fetch,
)
from fetchguard.filetypes import compare_extension_with_format, detect_format
from fetchguard.hashing import compute_sha256, verify_digest
from fetchguard.models import (
    CheckReport,
    Finding,
    FindingCode,
    FindingStatus,
    ReportResult,
)
from fetchguard.reporting import render

# Exit codes
EXIT_CODE_SUCCESS = 0
EXIT_CODE_CHECK_FAIL = 1
EXIT_CODE_OPERATION_ERROR = 2
EXIT_CODE_USAGE_ERROR = 3
EXIT_CODE_INCOMPLETE = 4


def main(argv: list[str] | None = None) -> None:
    """Entry point for the fetchguard CLI."""
    parser = argparse.ArgumentParser(
        prog="fetchguard",
        description=(
            "A CLI tool for inspecting downloaded files, detecting format mismatches, "
            "and verifying checksums without claiming files are safe."
        ),
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Display the installed version",
        default=None,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # inspect command
    inspect_parser = subparsers.add_parser(
        "inspect", help="Inspect a local file and report format, extension, and hash"
    )
    inspect_parser.add_argument("file", help="Path to the file to inspect")
    inspect_parser.add_argument(
        "--json", action="store_true", help="Emit machine-readable JSON output"
    )
    inspect_parser.add_argument(
        "--verbose", action="store_true", help="Show additional diagnostic details"
    )
    inspect_parser.add_argument(
        "--quiet", action="store_true", help="Suppress nonessential human output"
    )

    # verify command
    verify_parser = subparsers.add_parser(
        "verify", help="Verify a file's integrity against a checksum or manifest"
    )
    verify_parser.add_argument("file", help="Path to the file to verify")
    verify_parser.add_argument(
        "--sha256",
        help="Expected SHA-256 digest to verify against",
    )
    verify_parser.add_argument(
        "--checksums",
        help="Path to a checksum manifest file",
    )
    verify_parser.add_argument(
        "--signature",
        help="Path to a signature file to verify",
    )
    verify_parser.add_argument(
        "--keyring",
        help="Path to a JSON keyring file for signature verification",
    )
    verify_parser.add_argument(
        "--key-id",
        help="Key ID to use for signature verification",
    )
    verify_parser.add_argument(
        "--json", action="store_true", help="Emit machine-readable JSON output"
    )
    verify_parser.add_argument(
        "--quiet", action="store_true", help="Suppress nonessential human output"
    )

    # fetch command
    fetch_parser = subparsers.add_parser(
        "fetch", help="Download a file from a URL with optional checksum verification"
    )
    fetch_parser.add_argument("url", help="URL to download")
    fetch_parser.add_argument(
        "--output", "-o", required=True, help="Path to save the downloaded file"
    )
    fetch_parser.add_argument(
        "--sha256",
        help="Expected SHA-256 digest to verify after download",
    )
    fetch_parser.add_argument(
        "--connect-timeout",
        type=float,
        default=30.0,
        help="Connection timeout in seconds",
    )
    fetch_parser.add_argument(
        "--read-timeout",
        type=float,
        default=60.0,
        help="Read timeout in seconds",
    )
    fetch_parser.add_argument(
        "--max-size",
        type=int,
        default=1024 * 1024 * 1024,
        help="Maximum download size in bytes",
    )
    fetch_parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing destination file",
    )
    fetch_parser.add_argument(
        "--json", action="store_true", help="Emit machine-readable JSON output"
    )
    fetch_parser.add_argument(
        "--quiet", action="store_true", help="Suppress nonessential human output"
    )

    args = parser.parse_args(argv)

    if args.version:
        from importlib import metadata

        try:
            version = metadata.version("fetchguard")
        except metadata.PackageNotFoundError:
            version = "0.1.0"
        print(f"fetchguard version {version}")
        sys.exit(0)

    if args.command is None:
        parser.print_help()
        sys.exit(EXIT_CODE_USAGE_ERROR)

    if args.command == "inspect":
        do_inspect(args)
    elif args.command == "verify":
        do_verify(args)
    elif args.command == "fetch":
        do_fetch(args)


def do_inspect(args):
    """Handle the inspect command."""
    file_path = Path(args.file).resolve()

    # Check file exists
    if not file_path.exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(EXIT_CODE_OPERATION_ERROR)

    # Check file is readable
    try:
        file_size = file_path.stat().st_size
    except OSError as error:
        print(f"Error: Cannot read file: {error}", file=sys.stderr)
        sys.exit(EXIT_CODE_OPERATION_ERROR)

    # Get filename extension
    filename_extension = file_path.suffix.lstrip(".")
    if not filename_extension:
        filename_extension = ""

    # Detect format
    detected_format, detection_method = detect_format(str(file_path))

    # Compare extension with detected format
    extension_matches, detected_format, detection_method = (
        compare_extension_with_format(str(file_path), filename_extension)
    )

    # Compute SHA-256
    hash_digest = compute_sha256(str(file_path))

    # Build findings
    findings = []

    # Format detection finding
    if detected_format:
        findings.append(
            Finding(
                code=FindingCode.FORMAT_DETECTED,
                status=FindingStatus.PASS,
                message=f"Detected format: {detected_format}",
                check_name="format-detection",
            )
        )
    else:
        findings.append(
            Finding(
                code=FindingCode.FORMAT_UNKNOWN,
                status=FindingStatus.UNKNOWN,
                message="Format could not be determined",
                check_name="format-detection",
            )
        )

    # Extension match finding
    if detected_format is not None:
        if extension_matches is True:
            findings.append(
                Finding(
                    code=FindingCode.EXTENSION_MATCH,
                    status=FindingStatus.PASS,
                    message="Extension matches detected format",
                    check_name="extension-check",
                )
            )
        elif extension_matches is False:
            findings.append(
                Finding(
                    code=FindingCode.EXTENSION_MISMATCH,
                    status=FindingStatus.WARN,
                    message=(
                        f"Extension claims '{filename_extension}', "
                        f"but detected format is '{detected_format}'"
                    ),
                    check_name="extension-check",
                )
            )
        else:
            # extension_matches is None shouldn't happen when format is known,
            # but handle it defensively
            findings.append(
                Finding(
                    code=FindingCode.EXTENSION_UNVERIFIED,
                    status=FindingStatus.UNKNOWN,
                    message="Extension could not be verified against detected format",
                    check_name="extension-check",
                )
            )
    else:
        # No format detected; report that extension can't be validated
        findings.append(
            Finding(
                code=FindingCode.EXTENSION_UNVERIFIED,
                status=FindingStatus.UNKNOWN,
                message="Format could not be determined; extension unverified",
                check_name="extension-check",
            )
        )
    report = CheckReport.from_inspect(
        file_path=str(file_path),
        filename_extension=filename_extension,
        detected_format=detected_format,
        detection_method=detection_method,
        file_size=file_size,
        findings=findings,
        hash_digest=hash_digest,
    )

    # Render output
    if args.json or args.quiet:
        render(report, format="json")
    else:
        print(render(report, format="human"))

    # Map to exit code
    if any(f.status == FindingStatus.FAIL for f in findings):
        sys.exit(EXIT_CODE_CHECK_FAIL)
    elif any(f.status == FindingStatus.WARN for f in findings) and not any(
        f.status == FindingStatus.FAIL for f in findings
    ):
        # Warn but still success
        sys.exit(EXIT_CODE_SUCCESS)
    else:
        sys.exit(EXIT_CODE_SUCCESS)


def do_verify(args):
    """Handle the verify command."""
    file_path = Path(args.file).resolve()

    # Check file exists
    if not file_path.exists():
        print(f"Error: File not found: {args.file}", file=sys.stderr)
        sys.exit(EXIT_CODE_OPERATION_ERROR)

    findings = []

    from fetchguard.hashing import compute_sha256

    if args.sha256:
        # Verify against a single SHA-256 digest
        try:
            match = verify_digest(str(file_path), args.sha256)
        except ValueError as e:
            findings.append(
                Finding(
                    code=FindingCode.HASH_MISMATCH,
                    status=FindingStatus.FAIL,
                    message=f"Invalid digest format: {e}",
                    check_name="integrity-verification",
                )
            )
            report = CheckReport(
                operation="verify",
                file_path=str(file_path),
                supplied_digest=args.sha256,
                computed_digest="",
                checksum_algorithm="sha256",
                findings=findings,
                result=ReportResult.ERROR,
            )
            if args.json or args.quiet:
                render(report, format="json")
            else:
                print(render(report, format="human"))
            sys.exit(EXIT_CODE_USAGE_ERROR)

        computed = compute_sha256(str(file_path))

        if match:
            findings.append(
                Finding(
                    code=FindingCode.HASH_MATCH,
                    status=FindingStatus.PASS,
                    message="SHA-256 digest verified",
                    check_name="integrity-verification",
                )
            )
        else:
            findings.append(
                Finding(
                    code=FindingCode.HASH_MISMATCH,
                    status=FindingStatus.FAIL,
                    message=(
                        f"SHA-256 mismatch: expected {args.sha256!r}, "
                        f"computed {computed!r}"
                    ),
                    check_name="integrity-verification",
                )
            )

        report = CheckReport(
            operation="verify",
            file_path=str(file_path),
            supplied_digest=args.sha256,
            computed_digest=computed,
            checksum_algorithm="sha256",
            findings=findings,
            result=ReportResult.CHECKS_FAILED
            if any(f.status == FindingStatus.FAIL for f in findings)
            else ReportResult.CHECKS_PASSED,
        )

    elif args.checksums:
        # Verify against a checksum manifest
        try:
            with open(args.checksums, "r") as f:
                manifest_text = f.read()
        except OSError as e:
            findings.append(
                Finding(
                    code=FindingCode.CHECKSUM_NOT_FOUND,
                    status=FindingStatus.FAIL,
                    message=f"Cannot read checksum manifest: {e}",
                    check_name="checksum-manifest",
                )
            )
            report = CheckReport(
                operation="verify",
                file_path=str(file_path),
                supplied_digest="",
                computed_digest="",
                checksum_algorithm="sha256",
                findings=findings,
                result=ReportResult.ERROR,
            )
            if args.json or args.quiet:
                render(report, format="json")
            else:
                print(render(report, format="human"))
            sys.exit(EXIT_CODE_OPERATION_ERROR)

        from fetchguard.checksums import parse_sha256sums

        supplied_hash, parse_finding = parse_sha256sums(manifest_text, file_path.name)

        if parse_finding:
            findings.append(parse_finding)

        if supplied_hash:
            match, computed = verify_checksum(str(file_path), supplied_hash)
            if match:
                findings.append(
                    Finding(
                        code=FindingCode.CHECKSUM_VALID,
                        status=FindingStatus.PASS,
                        message="Checksum verified from manifest",
                        check_name="checksum-manifest",
                    )
                )
            else:
                findings.append(
                    Finding(
                        code=FindingCode.CHECKSUM_MISMATCH,
                        status=FindingStatus.FAIL,
                        message=(
                            f"Checksum mismatch: expected {supplied_hash!r}, "
                            f"computed {computed!r}"
                        ),
                        check_name="checksum-manifest",
                    )
                )

        report = CheckReport(
            operation="verify",
            file_path=str(file_path),
            supplied_digest=supplied_hash or "",
            computed_digest=compute_sha256(str(file_path)),
            checksum_algorithm="sha256",
            findings=findings,
            result=(
                ReportResult.CHECKS_FAILED
                if any(f.status == FindingStatus.FAIL for f in findings)
                else (
                    ReportResult.INCOMPLETE
                    if any(f.status == FindingStatus.UNKNOWN for f in findings)
                    else ReportResult.CHECKS_PASSED
                )
            ),
        )
    else:
        # No digest or checksums supplied
        findings.append(
            Finding(
                code=FindingCode.INTEGRITY_NOT_VERIFIED,
                status=FindingStatus.UNKNOWN,
                message=(
                    "No digest or checksum manifest supplied; integrity not verified"
                ),
                check_name="integrity-verification",
            )
        )
        report = CheckReport(
            operation="verify",
            file_path=str(file_path),
            supplied_digest="",
            computed_digest=compute_sha256(str(file_path)),
            checksum_algorithm="sha256",
            findings=findings,
            result=ReportResult.INCOMPLETE,
        )

    # Verify signature if --signature is provided
    if args.signature:
        if not args.keyring:
            findings.append(
                Finding(
                    code=FindingCode.AUTHENTICITY_UNSUPPORTED,
                    status=FindingStatus.FAIL,
                    message=(
                        "--signature requires --keyring to be specified"
                    ),
                    check_name="authenticity-verification",
                )
            )
        elif not args.key_id:
            findings.append(
                Finding(
                    code=FindingCode.AUTHENTICITY_UNSUPPORTED,
                    status=FindingStatus.FAIL,
                    message=(
                        "--signature requires --key-id to be specified"
                    ),
                    check_name="authenticity-verification",
                )
            )
        else:
            try:
                keyring = load_keyring(args.keyring)
            except AuthenticityError as error:
                findings.append(
                    Finding(
                        code=FindingCode.AUTHENTICITY_UNSUPPORTED,
                        status=FindingStatus.FAIL,
                        message=f"Cannot load keyring: {error}",
                        check_name="authenticity-verification",
                    )
                )
            else:
                is_valid, verified_key_id = verify_file_signature_against_keyring(
                    keyring,
                    args.key_id,
                    args.signature,
                    str(file_path),
                )
                if verified_key_id is None:
                    # Key not found in keyring
                    if args.key_id not in keyring:
                        findings.append(
                            Finding(
                                code=FindingCode.AUTHENTICITY_KEY_NOT_FOUND,
                                status=FindingStatus.FAIL,
                                message=(
                                    f"Key '{args.key_id}' not found in keyring"
                                ),
                                check_name="authenticity-verification",
                            )
                        )
                    else:
                        # Key found but signature invalid
                        findings.append(
                            Finding(
                                code=FindingCode.AUTHENTICITY_MISMATCH,
                                status=FindingStatus.FAIL,
                                message=(
                                    f"Signature verification failed: "
                                    f"signature does not match file for "
                                    f"key '{args.key_id}'"
                                ),
                                check_name="authenticity-verification",
                            )
                        )
                else:
                    findings.append(
                        Finding(
                            code=FindingCode.AUTHENTICITY_VERIFIED,
                            status=FindingStatus.PASS,
                            message=(
                                f"Signature verified using key "
                                f"'{verified_key_id}'"
                            ),
                            check_name="authenticity-verification",
                            evidence={
                                "key_id": verified_key_id,
                                "signature_file": args.signature,
                            },
                        )
                    )

        # Update report to include signature verification results
        any_fail = any(f.status == FindingStatus.FAIL for f in findings)
        any_pass = any(f.status == FindingStatus.PASS for f in findings)

        report = CheckReport(
            operation="verify",
            file_path=str(file_path),
            supplied_digest=report.supplied_digest,
            computed_digest=compute_sha256(str(file_path)),
            checksum_algorithm="sha256",
            findings=findings,
            result=ReportResult.CHECKS_FAILED
            if any_fail
            else (
                ReportResult.CHECKS_PASSED
                if any_pass
                else ReportResult.INCOMPLETE
            ),
        )

    # Render output
    if args.json or args.quiet:
        render(report, format="json")
    else:
        print(render(report, format="human"))

    # A requested checksum manifest that cannot establish a match is not success.
    if args.checksums and report.result == ReportResult.INCOMPLETE:
        sys.exit(EXIT_CODE_INCOMPLETE)
    if report.result == ReportResult.CHECKS_FAILED:
        sys.exit(EXIT_CODE_CHECK_FAIL)
    elif report.result == ReportResult.ERROR:
        sys.exit(EXIT_CODE_OPERATION_ERROR)
    elif report.result == ReportResult.INCOMPLETE:
        # No integrity evidence requested remains an explicitly inconclusive success.
        sys.exit(EXIT_CODE_SUCCESS)
    else:
        sys.exit(EXIT_CODE_SUCCESS)


def do_fetch(args):
    """Handle the fetch command."""
    from fetchguard.models import (
        ReportResult,
    )

    try:
        final_path, report = fetch(
            url=args.url,
            output_path=args.output,
            sha256=args.sha256,
            connect_timeout=args.connect_timeout,
            read_timeout=args.read_timeout,
            max_size=args.max_size,
            overwrite=args.overwrite,
        )

        # Update report with final info
        report.file_path = final_path
        report.filename_extension = Path(final_path).suffix.lstrip(".")

        # Render output
        if args.json or args.quiet:
            render(report, format="json")
        else:
            print(render(report, format="human"))

        # Map to exit code
        if report.result == ReportResult.CHECKS_FAILED:
            sys.exit(EXIT_CODE_CHECK_FAIL)
        elif report.result == ReportResult.ERROR:
            sys.exit(EXIT_CODE_OPERATION_ERROR)
        else:
            sys.exit(EXIT_CODE_SUCCESS)

    except DownloadTimeoutError as error:
        print(f"Download timed out: {error}", file=sys.stderr)
        sys.exit(EXIT_CODE_OPERATION_ERROR)
    except DownloadSizeError as error:
        print(f"Download too large: {error}", file=sys.stderr)
        sys.exit(EXIT_CODE_OPERATION_ERROR)
    except DownloadError as error:
        print(f"Download error: {error}", file=sys.stderr)
        sys.exit(EXIT_CODE_OPERATION_ERROR)
    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        sys.exit(EXIT_CODE_OPERATION_ERROR)


if __name__ == "__main__":
    main()
