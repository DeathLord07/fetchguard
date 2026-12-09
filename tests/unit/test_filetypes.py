"""Unit tests for FetchGuard filetype detection module.

Tests the V1 recognition catalog and format detection functions.
"""
import os
import tempfile

from fetchguard.filetypes import (
    V1_RECOGNITION_CATALOG,
    compare_extension_with_format,
    detect_format,
)


def create_test_file(content, suffix=""):
    """Create a temporary file with given content."""
    fd, path = tempfile.mkstemp(suffix=suffix)
    with os.fdopen(fd, "wb") as f:
        f.write(content)
    return path


def test_detect_zip():
    """Test ZIP file detection."""
    path = create_test_file(b"PK\x03\x04test", suffix=".zip")
    try:
        fmt, method = detect_format(path)
        # ZIP should be detectable
        assert fmt is not None, "ZIP format should be detectable"
        assert fmt == "zip", f"Expected 'zip', got '{fmt}'"
    finally:
        os.unlink(path)


def test_detect_png():
    """Test PNG file detection."""
    # PNG magic bytes: \x89PNG
    path = create_test_file(b"\x89PNG test", suffix=".png")
    try:
        fmt, method = detect_format(path)
        assert fmt is not None, "PNG format should be detectable"
        assert fmt == "png", f"Expected 'png', got '{fmt}'"
    finally:
        os.unlink(path)


def test_detect_unknown():
    """Test unknown file detection."""
    path = create_test_file(b"random bytes", suffix=".xyz")
    try:
        fmt, method = detect_format(path)
        # Unknown format is acceptable
        assert fmt is None or fmt == "unknown", f"Expected None or 'unknown', got '{fmt}'"
    finally:
        os.unlink(path)


def test_compare_extension_match():
    """Test extension/comparison with matching extension."""
    path = create_test_file(b"PK\x03\x04test", suffix=".zip")
    try:
        matches, detected, method = compare_extension_with_format(path, "zip")
        assert matches, "Matching extension should return True"
    finally:
        os.unlink(path)


def test_compare_extension_mismatch():
    """Test extension/comparison with mismatched extension."""
    path = create_test_file(b"PK\x03\x04test", suffix=".txt")
    try:
        matches, detected, method = compare_extension_with_format(path, "txt")
        assert not matches, "Mismatched extension should return False"
    finally:
        os.unlink(path)


def test_v1_catalog_not_empty():
    """Test that V1 recognition catalog has entries."""
    assert len(V1_RECOGNITION_CATALOG) > 0, "V1 catalog should have entries"
    # Check some known entries
    assert ".zip" in V1_RECOGNITION_CATALOG
    assert ".png" in V1_RECOGNITION_CATALOG
    assert ".pdf" in V1_RECOGNITION_CATALOG


def test_v1_catalog_has_required_formats():
    """Test that V1 catalog has the core format categories."""
    # Check archive formats
    assert ".zip" in V1_RECOGNITION_CATALOG
    assert ".tar" in V1_RECOGNITION_CATALOG
    assert ".gz" in V1_RECOGNITION_CATALOG
    
    # Check document formats
    assert ".pdf" in V1_RECOGNITION_CATALOG
    assert ".docx" in V1_RECOGNITION_CATALOG
    
    # Check image formats
    assert ".png" in V1_RECOGNITION_CATALOG
    assert ".jpg" in V1_RECOGNITION_CATALOG
    
    # Check executable formats
    assert ".exe" in V1_RECOGNITION_CATALOG
    
    # Check package formats
    assert ".deb" in V1_RECOGNITION_CATALOG
    assert ".apk" in V1_RECOGNITION_CATALOG