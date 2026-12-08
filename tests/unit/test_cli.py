"""Unit tests for FetchGuard CLI module (output format testing)."""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


def run_fetchguard(args):
    """Run fetchguard CLI with given arguments."""
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "fetchguard",
            *args,
        ],
        capture_output=True,
        text=True,
        cwd=REPOSITORY_ROOT,
    )
    return result


def test_inspect_zip_matching():
    """Test inspect with matching zip extension."""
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
        assert result.returncode == 0
        assert "PASS" in result.stdout
    finally:
        os.unlink(path)


def test_inspect_json_output():
    """Test inspect with --json flag."""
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
        result = run_fetchguard(["inspect", path, "--json"])
        assert result.returncode == 0
        # Should be valid JSON
        data = json.loads(result.stdout)
        assert "schema_version" in data
        assert "findings" in data
    finally:
        os.unlink(path)


def test_verify_correct_digest():
    """Test verify with correct digest."""
    fd, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, "wb") as f:
        f.write(b"test content")

    try:
        actual = hashlib.sha256(b"test content").hexdigest()
        result = run_fetchguard(["verify", "--sha256", actual, path])
        assert result.returncode == 0
        assert "PASS" in result.stdout or "checks_passed" in result.stdout.lower()
    finally:
        os.unlink(path)


def test_verify_wrong_digest():
    """Test verify with wrong digest."""
    fd, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, "wb") as f:
        f.write(b"test content")

    try:
        result = run_fetchguard(["verify", "--sha256", "wrong", path])
        assert result.returncode == 3
        assert "FAIL" in result.stdout or "checks_failed" in result.stdout.lower()
    finally:
        os.unlink(path)
