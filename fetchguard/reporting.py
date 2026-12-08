"""Rendering output for FetchGuard results.

Handles both human-readable and machine-readable (JSON) output formats.
Ensures stable field names, types, and schema versioning.
"""
from __future__ import annotations

import json
import sys
from typing import Any

from fetchguard.models import CheckReport, Finding, FindingStatus, ReportResult


def render_json(report: CheckReport) -> str:
    """Render a CheckReport as JSON string.

    Writes to stdout. Diagnostics go to stderr.

    Args:
        report: The CheckReport to render.

    Returns:
        JSON string representation of the report.
    """
    data = {
        "schema_version": report.schema_version,
        "fetchguard_version": report.fetchguard_version,
        "operation": report.operation,
        "file_path": report.file_path,
        "filename_extension": report.filename_extension,
        "detected_format": report.detected_format,
        "detection_method": report.detection_method,
        "file_size": report.file_size,
        "hash_algorithm": report.hash_algorithm,
        "hash_digest": report.hash_digest,
        "download_metadata": report.download_metadata,
        "findings": [f.to_dict() for f in report.findings],
        "result": report.result.value,
    }
    # Write JSON to stdout
    json.dump(data, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return json.dumps(data, indent=2)


def render_human(report: CheckReport) -> str:
    """Render a CheckReport as human-readable text.

    Args:
        report: The CheckReport to render.

    Returns:
        Human-readable string representation.
    """
    lines: list[str] = []

    # Header
    lines.append(f"File: {report.file_path}")
    lines.append(f"Extension: {report.filename_extension or 'unknown'}")

    # Detected format
    if report.detected_format:
        lines.append(f"Detected format: {report.detected_format}")
        if report.detection_method:
            lines.append(f"Detection method: {report.detection_method}")
    else:
        lines.append("Detected format: unknown")

    # File size
    if report.file_size > 0:
        lines.append(f"File size: {report.file_size} bytes")

    # Hash
    if report.hash_digest:
        algo = report.hash_algorithm or "unknown"
        lines.append(f"SHA-256: {report.hash_digest}")

    # Findings
    if report.findings:
        lines.append("")
        lines.append("Results:")
        for finding in report.findings:
            status_symbol = {
                FindingStatus.PASS: "PASS",
                FindingStatus.WARN: "WARN",
                FindingStatus.FAIL: "FAIL",
                FindingStatus.UNKNOWN: "UNKNOWN",
            }[finding.status]
            lines.append(f"  [{status_symbol}] {finding.message}")
    else:
        lines.append("")
        lines.append("Results: No checks performed.")

    # Overall result
    lines.append("")
    result_symbol = {
        ReportResult.CHECKS_PASSED: "PASS",
        ReportResult.CHECKS_FAILED: "FAIL",
        ReportResult.INCOMPLETE: "INCOMPLETE",
        ReportResult.ERROR: "ERROR",
    }[report.result]
    lines.append(f"Result: {result_symbol}")

    return "\n".join(lines)


def render(report: CheckReport, format: str = "human") -> str:
    """Render a report in the specified format.

    Args:
        report: The CheckReport to render.
        format: Output format ("human" or "json").

    Returns:
        Rendered string.
    """
    if format == "json":
        return render_json(report)
    else:
        return render_human(report)
