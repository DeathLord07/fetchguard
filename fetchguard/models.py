"""Typed result models for FetchGuard findings and reports."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional


class FindingStatus(Enum):
    """Status of a single finding."""

    PASS = "pass"
    WARN = "warn"
    FAIL = "fail"
    UNKNOWN = "unknown"


class FindingCode(Enum):
    """Machine-readable code for a finding."""

    HASH_MATCH = "HASH_MATCH"
    HASH_MISMATCH = "HASH_MISMATCH"
    EXTENSION_MISMATCH = "EXTENSION_MISMATCH"
    EXTENSION_MATCH = "EXTENSION_MATCH"
    EXTENSION_UNVERIFIED = "EXTENSION_UNVERIFIED"

    FORMAT_DETECTED = "FORMAT_DETECTED"
    FORMAT_UNKNOWN = "FORMAT_UNKNOWN"
    CHECKSUM_AMBIGUOUS = "CHECKSUM_AMBIGUOUS"
    CHECKSUM_NOT_FOUND = "CHECKSUM_NOT_FOUND"
    CHECKSUM_VALID = "CHECKSUM_VALID"
    CHECKSUM_MISMATCH = "CHECKSUM_MISMATCH"
    INTEGRITY_NOT_VERIFIED = "INTEGRITY_NOT_VERIFIED"
    AUTHENTICITY_NOT_CHECKED = "AUTHENTICITY_NOT_CHECKED"
    AUTHENTICITY_VERIFIED = "AUTHENTICITY_VERIFIED"
    AUTHENTICITY_MISMATCH = "AUTHENTICITY_MISMATCH"
    AUTHENTICITY_UNSUPPORTED = "AUTHENTICITY_UNSUPPORTED"
    AUTHENTICITY_KEY_NOT_FOUND = "AUTHENTICITY_KEY_NOT_FOUND"


@dataclass
class Finding:
    """A single finding/result from a check."""

    code: FindingCode
    status: FindingStatus
    message: str
    check_name: str
    evidence: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            "code": self.code.value,
            "status": self.status.value,
            "message": self.message,
            "check_name": self.check_name,
            "evidence": self.evidence,
        }


class ReportResult(Enum):
    """Overall result of a check operation."""

    CHECKS_PASSED = "checks_passed"
    CHECKS_FAILED = "checks_failed"
    INCOMPLETE = "incomplete"
    ERROR = "error"


@dataclass
class CheckReport:
    """A complete report for a file or operation.

    Used for inspect and verify operations. Fields specific to verify
    (supplied_digest, computed_digest, checksum_algorithm) are optional
    and default to empty/neutral values.
    """

    schema_version: str = "1.0.0"
    fetchguard_version: str = "0.1.0"
    operation: str = ""
    file_path: str = ""
    filename_extension: str = ""
    detected_format: Optional[str] = None
    detection_method: Optional[str] = None
    file_size: int = 0
    hash_algorithm: Optional[str] = None
    hash_digest: Optional[str] = None
    supplied_digest: str = ""
    computed_digest: str = ""
    checksum_algorithm: str = "sha256"
    download_metadata: dict[str, Any] = field(default_factory=dict)
    findings: list[Finding] = field(default_factory=list)
    result: ReportResult = ReportResult.INCOMPLETE

    def to_json(self) -> str:
        """Serialize to JSON string."""
        import json

        data = {
            "schema_version": self.schema_version,
            "fetchguard_version": self.fetchguard_version,
            "operation": self.operation,
            "file_path": self.file_path,
            "filename_extension": self.filename_extension,
            "detected_format": self.detected_format,
            "detection_method": self.detection_method,
            "file_size": self.file_size,
            "hash_algorithm": self.hash_algorithm,
            "hash_digest": self.hash_digest,
            "supplied_digest": self.supplied_digest,
            "computed_digest": self.computed_digest,
            "checksum_algorithm": self.checksum_algorithm,
            "download_metadata": self.download_metadata,
            "findings": [f.to_dict() for f in self.findings],
            "result": self.result.value,
        }
        return json.dumps(data, indent=2)

    @classmethod
    def from_inspect(
        cls,
        file_path: str,
        filename_extension: str,
        detected_format: Optional[str],
        detection_method: Optional[str],
        file_size: int,
        findings: list[Finding],
        hash_digest: Optional[str] = None,
        hash_algorithm: str = "sha256",
    ) -> CheckReport:
        """Create a report from an inspect operation."""
        result = (
            ReportResult.CHECKS_PASSED
            if all(f.status == FindingStatus.PASS for f in findings)
            else (
                ReportResult.CHECKS_FAILED
                if any(f.status == FindingStatus.FAIL for f in findings)
                else ReportResult.INCOMPLETE
            )
        )
        return cls(
            operation="inspect",
            file_path=file_path,
            filename_extension=filename_extension,
            detected_format=detected_format,
            detection_method=detection_method,
            file_size=file_size,
            hash_algorithm=hash_algorithm,
            hash_digest=hash_digest,
            findings=findings,
            result=result,
        )


@dataclass
class VerifyReport:
    """A report for a verify operation."""

    schema_version: str = "1.0.0"
    fetchguard_version: str = "0.1.0"
    operation: str = ""
    file_path: str = ""
    supplied_digest: str = ""
    computed_digest: str = ""
    checksum_algorithm: str = "sha256"
    findings: list[Finding] = field(default_factory=list)
    result: ReportResult = ReportResult.INCOMPLETE

    def to_json(self) -> str:
        """Serialize to JSON string."""
        import json

        data = {
            "schema_version": self.schema_version,
            "fetchguard_version": self.fetchguard_version,
            "operation": self.operation,
            "file_path": self.file_path,
            "supplied_digest": self.supplied_digest,
            "computed_digest": self.computed_digest,
            "checksum_algorithm": self.checksum_algorithm,
            "findings": [f.to_dict() for f in self.findings],
            "result": self.result.value,
        }
        return json.dumps(data, indent=2)
