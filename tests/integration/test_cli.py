"""Integration tests for FetchGuard CLI."""

import json
import os
import subprocess
import sys
import tempfile


def run_fetchguard(args, cwd=None):
    """Run fetchguard CLI with given arguments."""
    result = subprocess.run(
        [sys.executable, "-m", "fetchguard"] + args,
        capture_output=True,
        text=True,
        cwd=cwd,
    )
    return result


def test_inspect_help():
    """Test inspect command help."""
    result = run_fetchguard(["inspect", "--help"])
    assert result.returncode == 0
    assert "file" in result.stdout.lower()


def test_verify_help():
    """Test verify command help."""
    result = run_fetchguard(["verify", "--help"])
    assert result.returncode == 0


def test_version():
    """Test --version flag."""
    result = run_fetchguard(["--version"])
    assert result.returncode == 0
    assert "fetchguard" in result.stdout.lower()


def test_inspect_with_zip():
    """Test inspect with a real ZIP file."""
    # Create a ZIP file
    import io
    import zipfile

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("test.txt", "Hello")
    data = buf.getvalue()

    fd, path = tempfile.mkstemp(suffix=".zip")
    with os.fdopen(fd, "wb") as f:
        f.write(data)

    try:
        result = run_fetchguard(["inspect", path])
        assert result.returncode == 0, (
            f"Expected 0, got {result.returncode}. stderr: {result.stderr}"
        )
        # Check output contains expected info
        assert "zip" in result.stdout.lower() or "ZIP" in result.stdout
    finally:
        os.unlink(path)


def test_verify_sha256_correct():
    """Test verify with correct SHA-256."""
    import hashlib

    fd, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, "wb") as f:
        f.write(b"hello world")

    try:
        actual = hashlib.sha256(b"hello world").hexdigest()
        result = run_fetchguard(["verify", "--sha256", actual, path])
        assert result.returncode == 0, (
            f"Expected 0, got {result.returncode}. stderr: {result.stderr}"
        )
        assert "PASS" in result.stdout or "checks_passed" in result.stdout.lower()
    finally:
        os.unlink(path)


def test_verify_sha256_wrong():
    """Test verify with wrong SHA-256."""
    fd, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, "wb") as f:
        f.write(b"hello world")

    try:
        result = run_fetchguard(["verify", "--sha256", "wrongdigest", path])
        assert result.returncode == 3, f"Expected 3, got {result.returncode}"
        assert "FAIL" in result.stdout or "checks_failed" in result.stdout.lower()
    finally:
        os.unlink(path)


def test_verify_no_digest():
    """Test verify without digest flag."""
    fd, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, "wb") as f:
        f.write(b"hello world")

    try:
        result = run_fetchguard(["verify", path])
        assert result.returncode == 0, f"Expected 0, got {result.returncode}"
        assert "INCOMPLETE" in result.stdout or "not verified" in result.stdout.lower()
    finally:
        os.unlink(path)


def test_json_output():
    """Test --json output flag."""
    import hashlib

    fd, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, "wb") as f:
        f.write(b"hello world")

    try:
        actual = hashlib.sha256(b"hello world").hexdigest()
        result = run_fetchguard(["verify", "--sha256", actual, "--json", path])
        assert result.returncode == 0
        # Should be valid JSON
        data = json.loads(result.stdout)
        assert "schema_version" in data
        assert "result" in data
    finally:
        os.unlink(path)


def test_verify_missing_manifest_entry_is_nonzero_and_unknown(tmp_path):
    """Requested checksum evidence that is absent must not exit successfully."""
    import hashlib

    target = tmp_path / "payload.bin"
    target.write_bytes(b"payload")
    manifest = tmp_path / "SHA256SUMS"
    manifest.write_text(
        f"{hashlib.sha256(b'other').hexdigest()}  other.bin\\n",
        encoding="utf-8",
    )

    result = run_fetchguard(
        ["verify", str(target), "--checksums", str(manifest), "--json"]
    )

    assert result.returncode == 4
    report = json.loads(result.stdout)
    assert report["result"] == "incomplete"
    assert any(
        finding["code"] == "CHECKSUM_NOT_FOUND"
        and finding["status"] == "unknown"
        for finding in report["findings"]
    )


def test_fetch_requires_https(tmp_path):
    destination = tmp_path / "download.bin"
    result = run_fetchguard([
        "fetch", "http://example.test/file", "--output", str(destination), "--json"
    ])
    assert result.returncode == 2
    assert not destination.exists()
