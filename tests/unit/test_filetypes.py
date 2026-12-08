"""Unit tests for FetchGuard filetype detection module."""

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
    finally:
        os.unlink(path)


def test_detect_png():
    """Test PNG file detection."""
    # PNG magic bytes: \x89PNG
    path = create_test_file(b"\x89PNG test", suffix=".png")
    try:
        fmt, method = detect_format(path)
        assert fmt is not None, "PNG format should be detectable"
    finally:
        os.unlink(path)


def test_detect_unknown():
    """Test unknown file detection."""
    path = create_test_file(b"random bytes", suffix=".xyz")
    try:
        fmt, method = detect_format(path)
        # Unknown format is acceptable
        assert fmt is None or fmt == "unknown"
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
