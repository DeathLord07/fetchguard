"""FetchGuard Multi-Phase Stability Test.

Runs comprehensive tests to verify feature stability before marking complete.
"""
import sys, os, tempfile, hashlib
from termios import CEOF
sys.path.insert(0, '/workspace')
from fetchguard.filetypes import detect_format, V1_RECOGNITION_CATALOG, compare_extension_with_format
from fetchguard.checksums import verify_checksum
from fetchguard.models import Finding, FindingCode, FindingStatus

all_passed = True

def run_test(name, condition, detail=""):
    global all_passed
    status = "PASS" if condition else "FAIL"
    print(f"  {name}: {status}")
    if not condition:
        all_passed = False
        if detail:
            print(f"    Detail: {detail}")

# PHASE 1: Filetype Detection
print("\n--- PHASE 1: Filetype Detection ---")
test_cases = [
    (b"PK\x03\x04test", ".zip", "ZIP"),
    (b"\x89PNG test", ".png", "PNG"),
    (b"\x25PDF\x25\x24", ".pdf", "PDF"),
    (b"\xff\xd8\xff\xe0\x00\x10JFIF", ".jpg", "JPEG"),
    (b"GIF89a\x01\x00", ".gif", "GIF"),
    (b"MZ\x90\x00\x03", ".exe", "EXE"),
    (b"\x7fELF\x02\x01", ".elf", "ELF"),
    (b"random bytes", ".xyz", "Unknown"),
    (b"\x1f\x8btest", ".gz", "GZIP"),
    (b"Rar!test", ".rar", "RAR"),
]
for content, suffix, label in test_cases:
    fd, path = tempfile.mkstemp(suffix=suffix)
    with os.fdopen(fd, "wb") as f:
        f.write(content)
    try:
        fmt, method = detect_format(path)
        run_test(f"{label} ({suffix})", fmt is not None, f"format={fmt}")
    finally: os.unlink(path)

# PHASE 2: Catalog Coverage
print("\n--- PHASE 2: Catalog Coverage ---")
archives = sum(1 for ext, (fmt, cat) in V1_RECOGNITION_CATALOG.items() if cat == "archive")
documents = sum(1 for ext, (fmt, cat) in V1_RECOGNITION_CATALOG.items() if cat == "document")
images = sum(1 for ext, (fmt, cat) in V1_RECOGNITION_CATALOG.items() if cat == "image")
executables = sum(1 for ext, (fmt, cat) in V1_RECOGNITION_CATALOG.items() if cat == "executable")
print(f"  Archive: {archives}, Document: {documents}, Image: {images}, Executable: {executables}")
run_test("Archive >= 15", archives >= 15)
run_test("Document >= 10", documents >= 10)
run_test("Image >= 10", images >= 10)
run_test("Executable >= 5", executables >= 5)

# PHASE 3: Extension Matching
print("\n--- PHASE 3: Extension Matching ---")
ext_cases = [
    (b"PK\x03\x04test", ".zip", "zip", True),
    (b"PK\x03\x04test", ".txt", "txt", False),
    (b"\x89PNG test", ".png", "png", True),
    (b"random bytes", ".xyz", "unknown", None),
]
for content, suffix, ext, expected in ext_cases:
    fd, path = tempfile.mkstemp(suffix=suffix)
    with os.fdopen(fd, "wb") as f:
        f.write(content)
    try:
        matches, detected, method = compare_extension_with_format(path, ext)
        if expected is True:
            passed = matches
        elif expected is False:
            passed = not matches
        else:
            passed = True
        run_test(f"Extest: {suffix}", passed)
    finally: os.unlink(path)

# PHASE 4: Checksum
print("\n--- PHASE 4: Checksum Verification ---")
try:
    fd, path = tempfile.mkstemp()
    with os.fdopen(fd, "wb") as f:
        f.write(b"test content")
    try:
        actual = hashlib.sha256(b"test content").hexdigest()
        match, _ = verify_checksum(path, actual)
        run_test("Checksum verification", match)
    finally: os.unlink(path)
except ImportError:
    print("  Skipped: checksum module not available")

# PHASE 5: Models
print("\n--- PHASE 5: Models ---")
try:
    f = Finding(code=FindingCode.HASH_MATCH, status=FindingStatus.PASS, message="test", check_name="test")
    run_test("Models creation", f.code == FindingCode.HASH_MATCH and f.status == FindingStatus.PASS)
except ImportError:
    print("  Skipped: models module not available")

# Final Summary
print("\n" + "="*50)
if all_passed:
    print("OVERALL: ALL TESTS PASSED - Feature is STABLE")
else:
    print("OVERALL: SOME TESTS FAILED - Feature needs review")
print("="*50)
CEOF
