"""Checksum manifest parsing and verification.

Supports a documented subset of common checksum manifest formats.
Matches files to exactly one manifest entry.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Optional, Tuple

from fetchguard.models import Finding, FindingCode, FindingStatus

# Supported manifest formats
# Format: "algorithm  filename" or "algorithm  filename  (comment)"
# Example: "sha256  installer.zip" or "SHA256 installer.zip"


def parse_sha256sums(
    manifest_text: str,
    target_filename: str,
) -> Tuple[Optional[str], Optional[Finding]]:
    """Parse a SHA-256SUMS manifest and find the entry for a target file.

    Supports the common format: "hash  filename" with optional * or ? wildcards.

    Args:
        manifest_text: The full text of the SHA-256SUMS file.
        target_filename: The filename to look up in the manifest.

    Returns:
        A tuple of (computed_hash, finding).
        If no matching entry is found, computed_hash is None and finding indicates why.
    """
    entries: list[Tuple[str, str]] = []

    for line in manifest_text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        # Parse "hash  filename" or "hash *filename" or "filename  hash"
        match = re.match(r"^[a-f0-9]{64}\s+(.+)$", line, re.IGNORECASE)
        if match:
            hash_val = line[:64]
            filename = match.group(1).strip()
            entries.append((hash_val.lower(), filename.lower()))

    matching_entries = [
        (hash_val, filename)
        for hash_val, filename in entries
        if _filename_matches(filename, target_filename)
    ]

    if not matching_entries:
        return None, Finding(
            code=FindingCode.CHECKSUM_NOT_FOUND,
            status=FindingStatus.UNKNOWN,
            message=f"No matching entry found for '{target_filename}' in manifest",
            check_name="checksum-manifest",
        )

    if len(matching_entries) > 1:
        filenames = [filename for _, filename in matching_entries]
        return None, Finding(
            code=FindingCode.CHECKSUM_AMBIGUOUS,
            status=FindingStatus.FAIL,
            message=(
                f"Ambiguous match: '{target_filename}' matches multiple entries: "
                f"{', '.join(filenames)}"
            ),
            check_name="checksum-manifest",
        )

    hash_val, _ = matching_entries[0]
    return hash_val, None


def _filename_matches(manifest_entry: str, target: str) -> bool:
    """Check exact and simple wildcard filename matches."""
    if manifest_entry.lower() == target.lower():
        return True

    target_basename = target.replace("\\", "/").split("/")[-1]
    manifest_basename = manifest_entry.replace("\\", "/").split("/")[-1]
    if manifest_basename.lower() == target_basename.lower():
        return True

    pattern = re.escape(manifest_entry).replace(r"\*", ".*").replace(r"\?", ".")
    if re.match(pattern, target, re.IGNORECASE):
        return True

    pattern = re.escape(manifest_entry).replace(r"\*", ".*").replace(r"\?", ".")
    return re.match(pattern, target_basename, re.IGNORECASE) is not None


def verify_checksum(
    file_path: str,
    supplied_hash: str,
    algorithm: str = "sha256",
) -> Tuple[bool, str]:
    """Verify a file's checksum against a supplied hash value."""
    import hashlib

    supplied_hash = supplied_hash.strip().lower()

    sha_fn = getattr(hashlib, algorithm)()
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(65536)
            if not chunk:
                break
            sha_fn.update(chunk)

    computed_hash = sha_fn.hexdigest().lower()
    return computed_hash == supplied_hash, computed_hash
