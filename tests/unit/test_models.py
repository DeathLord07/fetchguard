"""Unit tests for FetchGuard models module."""

from fetchguard.models import (
    CheckReport,
    Finding,
    FindingCode,
    FindingStatus,
    ReportResult,
)


def test_finding_creation():
    """Test Finding dataclass creation."""
    f = Finding(
        code=FindingCode.HASH_MATCH,
        status=FindingStatus.PASS,
        message="Test message",
        check_name="test-check",
    )
    assert f.code == FindingCode.HASH_MATCH
    assert f.status == FindingStatus.PASS
    assert f.message == "Test message"
    assert f.check_name == "test-check"
    assert f.evidence == {}


def test_finding_to_dict():
    """Test Finding to_dict method."""
    f = Finding(
        code=FindingCode.EXTENSION_MISMATCH,
        status=FindingStatus.WARN,
        message="Extension mismatch",
        check_name="ext-check",
        evidence={"expected": "pdf", "got": "zip"},
    )
    d = f.to_dict()
    assert d["code"] == "EXTENSION_MISMATCH"
    assert d["status"] == "warn"
    assert d["message"] == "Extension mismatch"
    assert d["check_name"] == "ext-check"
    assert d["evidence"] == {"expected": "pdf", "got": "zip"}


def test_finding_status_enum():
    """Test FindingStatus enum values."""
    assert FindingStatus.PASS.value == "pass"
    assert FindingStatus.WARN.value == "warn"
    assert FindingStatus.FAIL.value == "fail"
    assert FindingStatus.UNKNOWN.value == "unknown"


def test_finding_code_enum():
    """Test FindingCode enum values."""
    assert FindingCode.HASH_MATCH.value == "HASH_MATCH"
    assert FindingCode.EXTENSION_MISMATCH.value == "EXTENSION_MISMATCH"
    assert FindingCode.FORMAT_DETECTED.value == "FORMAT_DETECTED"


def test_checkreport_creation():
    """Test CheckReport dataclass creation."""
    report = CheckReport(
        operation="inspect",
        file_path="/test/file.zip",
        filename_extension="zip",
        detected_format="zip",
        detection_method="signature",
        file_size=1024,
        hash_digest="abc123",
        findings=[],
    )
    assert report.operation == "inspect"
    assert report.file_path == "/test/file.zip"
    assert report.filename_extension == "zip"
    assert report.detected_format == "zip"
    assert report.file_size == 1024
    assert report.hash_digest == "abc123"
    assert report.result == ReportResult.INCOMPLETE  # default


def test_checkreport_to_json():
    """Test CheckReport JSON serialization."""
    report = CheckReport(
        operation="inspect",
        file_path="/test/file.zip",
        filename_extension="zip",
        detected_format="zip",
        detection_method="signature",
        file_size=1024,
        hash_digest="abc123",
        findings=[],
    )
    json_str = report.to_json()
    assert isinstance(json_str, str)
    assert "inspect" in json_str
    assert "/test/file.zip" in json_str
    assert "zip" in json_str


def test_checkreport_from_inspect():
    """Test CheckReport.from_inspect classmethod."""
    from fetchguard.models import Finding, FindingCode, FindingStatus

    findings = [
        Finding(
            code=FindingCode.FORMAT_DETECTED,
            status=FindingStatus.PASS,
            message="Detected format: zip",
            check_name="format-detection",
        ),
    ]

    report = CheckReport.from_inspect(
        file_path="/test/file.zip",
        filename_extension="zip",
        detected_format="zip",
        detection_method="signature",
        file_size=1024,
        findings=findings,
        hash_digest="abc123",
    )

    assert report.operation == "inspect"
    assert report.file_path == "/test/file.zip"
    assert report.filename_extension == "zip"
    assert report.detected_format == "zip"
    assert report.file_size == 1024
    assert report.hash_digest == "abc123"
    assert len(report.findings) == 1
    assert report.result == ReportResult.CHECKS_PASSED  # all pass


def test_reportresult_enum():
    """Test ReportResult enum values."""
    assert ReportResult.CHECKS_PASSED.value == "checks_passed"
    assert ReportResult.CHECKS_FAILED.value == "checks_failed"
    assert ReportResult.INCOMPLETE.value == "incomplete"
    assert ReportResult.ERROR.value == "error"
