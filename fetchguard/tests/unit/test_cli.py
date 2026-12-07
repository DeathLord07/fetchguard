"""Unit tests for FetchGuard CLI module (output format testing)."""

import subprocess
import sys
import json
import tempfile
import os
import hashlib

def run_fetchguard(args):
    """Run fetchguard CLI with given arguments."""
    result = subprocess.run(
        [sys.executable, "-c", 
         f"import sys; sys.path.insert(0, '/workspace/fetchguard/src'); from fetchguard.cli import main; main({args!r})"],
        capture_output=True,
        text=True,
    )
    return result

def test_inspect_zip_matching():
    """Test inspect with matching zip extension."""
    import zipfile
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as zf:
        zf.writestr('test.txt', 'Hello')
    data = buf.getvalue()
    
    fd, path = tempfile.mkstemp(suffix=".zip")
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
    
    try:
        result = subprocess.run(
            [sys.executable, "-c",
             f"import sys; sys.path.insert(0, '/workspace/fetchguard/src'); from fetchguard.cli import main; main(['inspect', {path!r}])"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "PASS" in result.stdout
    finally:
        os.unlink(path)

def test_inspect_json_output():
    """Test inspect with --json flag."""
    import zipfile
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as zf:
        zf.writestr('test.txt', 'Hello')
    data = buf.getvalue()
    
    fd, path = tempfile.mkstemp(suffix=".zip")
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
    
    try:
        result = subprocess.run(
            [sys.executable, "-c",
             f"import sys; sys.path.insert(0, '/workspace/fetchguard/src'); from fetchguard.cli import main; main(['inspect', {path!r}, '--json'])]"],
            capture_output=True,
            text=True,
        )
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
    with os.fdopen(fd, 'wb') as f:
        f.write(b"test content")
    
    try:
        actual = hashlib.sha256(b"test content").hexdigest()
        result = subprocess.run(
            [sys.executable, "-c",
             f"import sys; sys.path.insert(0, '/workspace/fetchguard/src'); from fetchguard.cli import main; main(['verify', '--sha256', {actual!r}, {path!r}])"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "PASS" in result.stdout or "checks_passed" in result.stdout.lower()
    finally:
        os.unlink(path)

def test_verify_wrong_digest():
    """Test verify with wrong digest."""
    fd, path = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, 'wb') as f:
        f.write(b"test content")
    
    try:
        result = subprocess.run(
            [sys.executable, "-c",
             f"import sys; sys.path.insert(0, '/workspace/fetchguard/src'); from fetchguard.cli import main; main(['verify', '--sha256', 'wrong', {path!r}])"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1
        assert "FAIL" in result.stdout or "checks_failed" in result.stdout.lower()
    finally:
        os.unlink(path)
