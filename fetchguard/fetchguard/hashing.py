"""Streaming SHA-256 hashing for file verification."""

import hashlib
import os
from typing import BinaryIO, Optional


def compute_sha256(file_path: str, chunk_size: int = 65536) -> str:
    """Compute SHA-256 digest of a file using streaming reads.

    Reads the file in chunks to avoid loading the entire file into memory.

    Args:
        file_path: Path to the file to hash.
        chunk_size: Number of bytes to read at a time (default: 64KB).

    Returns:
        Hex-encoded SHA-256 digest string.

    Raises:
        FileNotFoundError: If the file does not exist.
        OSError: If the file cannot be read.
    """
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            sha256.update(chunk)
    return sha256.hexdigest()


def compute_sha256_from_stream(
    stream: BinaryIO, expected_size: Optional[int] = None, chunk_size: int = 65536
) -> str:
    """Compute SHA-256 digest from a binary stream.

    Args:
        stream: Open binary stream to hash.
        expected_size: Optional expected size in bytes for progress tracking.
        chunk_size: Number of bytes to read at a time (default: 64KB).

    Returns:
        Hex-encoded SHA-256 digest string.
    """
    sha256 = hashlib.sha256()
    while True:
        chunk = stream.read(chunk_size)
        if not chunk:
            break
        sha256.update(chunk)
    return sha256.hexdigest()


def verify_digest(
    file_path: str, supplied_digest: str, algorithm: str = "sha256"
) -> bool:
    """Verify a file's digest against a supplied value.

    Args:
        file_path: Path to the file to verify.
        supplied_digest: The expected digest in hex (case-insensitive).
        algorithm: Hash algorithm to use (default: sha256).

    Returns:
        True if the digest matches, False otherwise.

    Raises:
        ValueError: If the supplied digest format is invalid.
        FileNotFoundError: If the file does not exist.
        OSError: If the file cannot be read.
    """
    supplied_digest = supplied_digest.strip().lower()

    # Validate digest format
    if not supplied_digest or len(supplied_digest) != 64:
        raise ValueError(f"Invalid SHA-256 digest format: {supplied_digest!r}")

    computed = compute_sha256(file_path)
    return computed == supplied_digest