"""File type detection using magic signatures.

Uses the `filetype` library for lightweight Python-based signature detection.
Reports format detection separately from filename extension.
"""

from __future__ import annotations

from typing import Optional, Tuple

# V1 recognition targets from the product plan
V1_RECOGNITION_CATALOG = {
    # Archives and compression
    ".zip": ("zip", "archive"),
    ".gz": ("gzip", "archive"),
    ".tar": ("tar", "archive"),
    ".7z": ("7z", "archive"),
    ".rar": ("rar", "archive"),
    ".xz": ("xz", "archive"),
    ".bz2": ("bzip2", "archive"),
    ".zst": ("zstandard", "archive"),
    ".tgz": ("tar.gz", "archive"),
    ".tar.gz": ("tar.gz", "archive"),
    ".ace": ("ace", "archive"),
    ".jar": ("jar", "archive"),
    ".war": ("war", "archive"),
    ".ear": ("ear", "archive"),
    # Documents
    ".pdf": ("pdf", "document"),
    ".rtf": ("rtf", "document"),
    ".doc": ("doc", "document"),
    ".docx": ("docx", "document"),
    ".xls": ("xls", "document"),
    ".xlsx": ("xlsx", "document"),
    ".ppt": ("ppt", "document"),
    ".pptx": ("pptx", "document"),
    ".odt": ("odt", "document"),
    ".ods": ("ods", "document"),
    ".odp": ("odp", "document"),
    # Images
    ".png": ("png", "image"),
    ".jpg": ("jpeg", "image"),
    ".jpeg": ("jpeg", "image"),
    ".gif": ("gif", "image"),
    ".webp": ("webp", "image"),
    ".tif": ("tiff", "image"),
    ".tiff": ("tiff", "image"),
    ".bmp": ("bmp", "image"),
    ".svg": ("svg", "image"),
    ".ico": ("ico", "image"),
    ".ai": ("ai", "image"),
    ".eps": ("eps", "image"),
    # Executables
    ".exe": ("pe", "executable"),
    ".dll": ("pe", "executable"),
    ".elf": ("elf", "executable"),
    ".so": ("elf", "executable"),
    ".dylib": ("macho", "executable"),
    # Packages
    ".deb": ("deb", "package"),
    ".rpm": ("rpm", "package"),
    ".whl": ("wheel", "package"),
    ".apk": ("apk", "package"),
    # Disk images
    ".iso": ("iso", "disk_image"),
    ".img": ("img", "disk_image"),
    # Data and runtimes
    ".sqlite": ("sqlite", "data"),
    ".sqlite3": ("sqlite", "data"),
    ".db": ("sqlite", "data"),
    ".wasm": ("wasm", "runtime"),
    ".py": ("py", "runtime"),
    ".js": ("js", "runtime"),
    ".ts": ("ts", "runtime"),
    ".css": ("css", "runtime"),
    ".html": ("html", "runtime"),
    # Audio
    ".mp3": ("mp3", "audio"),
    ".wav": ("wav", "audio"),
    ".flac": ("flac", "audio"),
    ".aac": ("aac", "audio"),
    ".ogg": ("ogg", "audio"),
    ".wma": ("wma", "audio"),
    # Video
    ".mp4": ("mp4", "video"),
    ".avi": ("avi", "video"),
    ".mov": ("mov", "video"),
    ".mkv": ("mkv", "video"),
    ".wmv": ("wmv", "video"),
    ".flv": ("flv", "video"),
}


def detect_format(file_path: str) -> Tuple[Optional[str], Optional[str]]:
    """Detect the likely format of a file using magic signatures.

    Uses the `filetype` library as the primary detector, with fallback
    to known signatures.

    Args:
        file_path: Path to the file to inspect.

    Returns:
        A tuple of (detected_format_name, detection_method).
        If format cannot be determined, returns (None, None).
    """
    # Try using filetype library first
    try:
        import filetype  # type: ignore[import-not-found]

        kind = filetype.guess(file_path)
        if kind is not None:
            return kind.mime, kind.extension
    except Exception:
        pass  # filetype not available or failed, fall through

    # Fallback: read magic bytes and check known signatures
    try:
        with open(file_path, "rb") as f:
            header = f.read(32)
    except (OSError, IOError):
        return None, None

    if not header:
        return None, None

    # Check known signatures
    for sig, fmt in _KNOWN_SIGNATURES.items():
        if header.startswith(sig):
            return fmt, "signature"

    # Try catalog-based detection
    detected = _detect_from_catalog(header)
    if detected:
        return detected, "catalog"

    return None, None


_KNOWN_SIGNATURES = {
    b"\x7fELF": "elf",
    b"\xfe\xed\xfa\xce": "mach-o",
    b"PK\x03\x04": "zip",
    b"\x1f\x8b": "gzip",
    b"Rar": "rar",
    b"7z\xbc\xaf\x27\x1c": "7z",
    b"\x89PNG": "png",
    b"\xff\xd8\xff": "jpeg",
    b"GIF87a": "gif",
    b"GIF89a": "gif",
    b"II\x2a\x00": "tiff",
    b"MM\x00\x2a": "tiff",
    b"BM": "bmp",
    b"SQLite format 3": "sqlite",
    b"\x1f\x9d": "xz",
    b"\xfd7zXZ\x00": "xz",
    b"LZ4": "lz4",
    b"Zstandard": "zstd",
    b"\\x42\\x5a\\x68": "bzip2",
    b"\\x28\\xb5\\x2f\\xfd": "tar",
    b"TAR\\0": "tar",
}


def _detect_from_catalog(header: bytes) -> Optional[str]:
    """Try to detect format from header bytes using catalog rules."""
    # ZIP: PK\x03\x04
    if header.startswith(b"PK\x03\x04"):
        return "zip"
    # gzip: \x1f\x8b
    if header.startswith(b"\x1f\x8b"):
        return "gzip"
    # PNG: \x89PNG
    if header.startswith(b"\x89PNG"):
        return "png"
    # JPEG: \xff\xd8\xff
    if header.startswith(b"\xff\xd8\xff"):
        return "jpeg"
    # GIF: GIF87a or GIF89a
    if header.startswith(b"GIF87a") or header.startswith(b"GIF89a"):
        return "gif"
    # RTF: OdtTxt
    if header.startswith(b"OdtTxt"):
        return "rtf"
    # SQLite: SQLite format 3
    if header.startswith(b"SQLite format 3"):
        return "sqlite"
    # ISO: might start with "CD001" or "CID001"
    if header.startswith(b"CD001") or header.startswith(b"CID001"):
        return "iso"
    # PE: MZ header
    if header[:2] == b"MZ":
        return "pe"
    # ELF: \x7fELF
    if header[:4] == b"\x7fELF":
        return "elf"
    # Mach-O: \xfe\xed\xfa\xce
    if header[:4] == b"\xfe\xed\xfa\xce":
        return "mach-o"
    # 7z: \xbc\xaf\x27\x1c
    if header[:4] == b"\xbc\xaf\x27\x1c":
        return "7z"
    # Rar: starts with "Rar"
    if header[:3] == b"Rar":
        return "rar"
    # XZ: \xfd7zXZ\x00
    if header[:6] == b"\xfd7zXZ\x00":
        return "xz"
    # BZip2: \x42\x5a\x68
    if header[:3] == b"\x42\x5a\x68":
        return "bzip2"
    # Zstandard: "Zstandard"
    if header.startswith(b"Zstandard"):
        return "zstd"

    return None


def compare_extension_with_format(
    file_path: str, filename_extension: str
) -> Tuple[Optional[bool], Optional[str], Optional[str]]:
    """Compare a filename extension with the detected format.

    Args:
        file_path: Path to the file.
        filename_extension: The file's extension (without leading dot, or with it).

    Returns:
        A tuple of (extension_matches, detected_format, detection_method).
        extension_matches is True if the extension matches the detected format,
        False if the extension does not match, or None if the format could not
        be determined (unknown rather than a pass).
    """
    # Normalize the extension: strip leading dot, lowercase
    normalized_ext = filename_extension.lstrip(".").lower()

    # Detect the format
    detected_format, detection_method = detect_format(file_path)

    if detected_format is None:
        # Could not detect format - return None to indicate unknown
        # rather than converting an unknown into a pass
        return None, None, None

    # Normalize detected format name
    detected_normalized = detected_format.lower()

    # Check if the extension matches the detected format
    matches = False

    # Check direct match
    if normalized_ext == detected_normalized:
        matches = True
    # Check if extension is in catalog and maps to same format
    elif normalized_ext in V1_RECOGNITION_CATALOG:
        catalog_format = V1_RECOGNITION_CATALOG[normalized_ext][0]
        if catalog_format == detected_normalized:
            matches = True

    return matches, detected_format, detection_method
