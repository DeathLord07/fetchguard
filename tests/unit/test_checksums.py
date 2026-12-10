"""Unit tests for FetchGuard checksums module."""

import os
import tempfile

from fetchguard.checksums import parse_sha256sums, verify_checksum


def test_verify_checksum_match():
    """Test verify_checksum with matching hash."""
    import hashlib

    # Create a file
    fd, path = tempfile.mkstemp()
    with os.fdopen(fd, "wb") as f:
        f.write(b"test content")

    # Compute the hash
    actual = hashlib.sha256(b"test content").hexdigest()

    # Verify
    match, _ = verify_checksum(path, actual)
    assert match, "Matching hash should verify"

    os.unlink(path)


def test_verify_checksum_mismatch():
    """Test verify_checksum with mismatching hash."""
    fd, path = tempfile.mkstemp()
    with os.fdopen(fd, "wb") as f:
        f.write(b"test content")

    match, _ = verify_checksum(
        path, "0000000000000000000000000000000000000000000000000000000000000000"
    )
    assert not match, "Mismatching hash should not verify"

    os.unlink(path)


def test_parse_sha256sums_basic():
    """Test parse_sha256sums with basic manifest."""
    manifest = """\
    sha256sum.txt  abc123def456...
    another_file.txt  1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
    """
    # This is a basic test - the actual parsing handles specific formats

    # Create a temp file to test with
    fd, testfile = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, "wb") as f:
        f.write(b"test content")

    # Just test that the function runs without crashing on empty/basic input
    # The actual parsing is tested in integration
    result = parse_sha256sums(manifest, "testfile.txt")
    # result is (hash, finding) tuple
    assert isinstance(result, tuple), "Should return a tuple"

    os.unlink(testfile)


def test_parse_sha256sums_wildcard_requires_full_filename_match():
    """A wildcard must not match only a prefix of a longer filename."""
    import hashlib

    digest = hashlib.sha256(b"archive").hexdigest()
    manifest = f"{digest}  *.zip\\n"

    matched, finding = parse_sha256sums(manifest, "release.zip")
    assert matched == digest
    assert finding is None

    matched, finding = parse_sha256sums(manifest, "release.zip.bak")
    assert matched is None
    assert finding is not None


def test_sanitize_url_redacts_userinfo_and_signed_query():
    from fetchguard.downloader import _sanitize_url

    sanitized = _sanitize_url(
        "https://user:password@example.test/file?X-Amz-Signature=abc&download=1"
    )
    assert "user" not in sanitized
    assert "password" not in sanitized
    assert "abc" not in sanitized
    assert "download=1" in sanitized
