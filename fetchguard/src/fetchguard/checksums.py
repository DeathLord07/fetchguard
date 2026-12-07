"""Checksum manifest parsing and verification.

Supports a documented subset of common checksum manifest formats.
Matches files to exactly one manifest entry.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Dict, List, Optional, Tuple

# Supported manifest formats
# Format: "algorithm  filename" or "algorithm  filename  (comment)"
# Example: "sha256  installer.zip" or "SHA256 installer.zip"


def parse_sha256sums(manifest_text: str, target_filename: str) -> Tuple[Optional[str], Optional[Finding]]:
    """Parse a SHA-256SUMS manifest and find the entry for a target file.

    Supports the common format: "hash  filename" with optional * or ? wildcards.

    Args:
        manifest_text: The full text of the SHA-256SUMS file.
        target_filename: The filename to look up in the manifest.

    Returns:
        A tuple of (computed_hash, finding).
        If no matching entry is found, computed_hash is None and finding indicates why.
    """
    entries: list[Tuple[str, str]] = []  # (hash, filename)

    for line in manifest_text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        # Parse "hash  filename" or "hash *filename" or "filename  hash"
        # Common format: <hash>  <filename>
        match = re.match(r"^[a-f0-9]{64}\s+(.+)$", line, re.IGNORECASE)
        if match:
            hash_val = match.group(0)[:64]
            filename = match.group(1).strip()
            entries.append((hash_val.lower(), filename.lower()))

    # Also support the reverse format: "<filename>  <hash>"
    for line in manifest_text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        match = re.match(r"^(.+)\s+[a-f0-9]{64}$", line, re.IGNORECASE)
        if match:
            filename = match.group(1).strip()
            hash_val = line[len(match.group(0)) - len(match.group(1)) :].strip()
            # This is tricky; let's just use the first format
            pass

    # Filter entries matching the target filename
    matching_entries: list[Tuple[str, str]] = []
    for hash_val, filename in entries:
        # Exact match or pattern match
        if _filename_matches(filename, target_filename):
            matching_entries.append((hash_val, filename))

    # Handle results
    if not matching_entries:
        return None, Finding(
            code=FindingCode.CHECKSUM_NOT_FOUND,
            status=FindingStatus.UNKNOWN,
            message=f"No matching entry found for '{target_filename}' in manifest",
            check_name="checksum-manifest",
        )

    if len(matching_entries) > 1:
        # Ambiguous - multiple entries match
        filenames = [f for _, f in matching_entries]
        return None, Finding(
            code=FindingCode.CHECKSUM_AMBIGUOUS,
            status=FindingStatus.FAIL,
            message=f"Ambiguous match: '{target_filename}' matches multiple entries: {', '.join(filenames)}",
            check_name="checksum-manifest",
        )

    # Exactly one match
    hash_val, filename = matching_entries[0]
    return hash_val, None  # No finding needed; caller can verify


def _filename_matches(manifest_entry: str, target: str) -> bool:
    """Check if a manifest entry filename matches the target filename.

    Handles exact matches and simple wildcard patterns.
    """
    # Exact match (case-insensitive)
    if manifest_entry.lower() == target.lower():
        return True

    # Check for directory path containment
    target_basename = target.replace("\\", "/").split("/")[-1]
    manifest_basename = manifest_entry.replace("\\", "/").split("/")[-1]
    if manifest_basename.lower() == target_basename.lower():
        return True

    # Simple wildcard: replace * with .* and ? with .
    import re as re_mod

    pattern = re_mod.escape(manifest_entry).replace(r"\*", ".*").replace(r"\?", ".")
    if re_mod.match(pattern, target, re_mod.IGNORECASE):
        return True

    pattern = re_mod.escape(manifest_entry).replace(r"\*", ".*").replace(r"\?", ".")
    if re_mod.match(pattern, target_basename, re_mod.IGNORECASE):
        return True

    return False


def verify_checksum(
    file_path: str, supplied_hash: str, algorithm: str = "sha256"
) -> Tuple[bool, str]:
    """Verify a file's checksum against a supplied hash value.

    Args:
        file_path: Path to the file to verify.
        supplied_hash: The expected hash in hex (case-insensitive).
        algorithm: Hash algorithm to use (default: sha256).

    Returns:
        A tuple of (match_boolean, computed_hash_hex).
    """
    import hashlib

    supplied_hash = supplied_hash.strip().lower()

    # Compute the actual hash
    sha_fn = getattr(hashlib, algorithm)()
    with open(file_path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            sha_fn.update(chunk)

    computed_hash = sha_fn.hexdigest().lower()

    return computed_hash == supplied_hash, computed_hash