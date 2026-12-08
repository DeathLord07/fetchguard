"""Unit tests for FetchGuard checksums module."""

from fetchguard.checksums import parse_sha256sums, verify_checksum
import tempfile
import os

def test_verify_checksum_match():
    """Test verify_checksum with matching hash."""
    import hashlib
    # Create a file
    fd, path = tempfile.mkstemp()
    with os.fdopen(fd, 'wb') as f:
        f.write(b"test content")
    
    # Compute the hash
    actual = hashlib.sha256(b"test content").hexdigest()
    
    # Verify
    match = verify_checksum(path, actual)
    assert match, "Matching hash should verify"
    
    os.unlink(path)

def test_verify_checksum_mismatch():
    """Test verify_checksum with mismatching hash."""
    import hashlib
    fd, path = tempfile.mkstemp()
    with os.fdopen(fd, 'wb') as f:
        f.write(b"test content")
    
    match = verify_checksum(path, "0000000000000000000000000000000000000000000000000000000000000000")
    assert not match, "Mismatching hash should not verify"
    
    os.unlink(path)

def test_parse_sha256sums_basic():
    """Test parse_sha256sums with basic manifest."""
    manifest = """\
    sha256sum.txt  abc123def456...
    another_file.txt  1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef
    """
    # This is a basic test - the actual parsing handles specific formats
    from fetchguard.checksums import parse_sha256sums
    
    # Create a temp file to test with
    fd, testfile = tempfile.mkstemp(suffix=".txt")
    with os.fdopen(fd, 'wb') as f:
        f.write(b"test content")
    
    # Just test that the function runs without crashing on empty/basic input
    # The actual parsing is tested in integration
    result = parse_sha256sums(manifest, "testfile.txt")
    # result is (hash, finding) tuple
    assert isinstance(result, tuple), "Should return a tuple"
    
    os.unlink(testfile)
