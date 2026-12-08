# FetchGuard

## Production-Grade Python 3.13 CLI for Download File Inspection

**FetchGuard** helps users determine whether a downloaded file matches its claimed format and any supplied integrity evidence—without claiming files are safe.

### Critical Philosophy

FetchGuard **reports evidence; it does not declare files safe**. All results separate these concepts:

- Format detection ≠ Safety validation
- Hash match ≠ Authenticity verification
- Extension recognition ≠ File safety

### V1 Core Features (Completed)

| Command | Description |
|---------|-------------|
| fetchguard inspect FILE | Reports size, SHA-256, extension, detected format, extension mismatch warnings |
| fetchguard verify --sha256 DIGEST FILE | Verifies file against expected digest; reports PASS/FAIL with both digests |
| fetchguard verify FILE | Reports integrity not verified when no digest supplied |
| fetchguard --version | Displays installed version |
| fetchguard --json FILE | Machine-readable JSON output with versioned schema |

### Production Roadmap (17 Milestones)

All roadmap tracking is maintained in Linear issues #1-17:

| Issue # | Title | Status |
|---------|-------|--------|
| #1 | FetchGuard V1 Core Implementation | Completed |
| #2 | Milestone 2: Checksum Verification | Completed |
| #3 | Milestone 3: Safe Downloads | Completed |
| #4 | Milestone 4: Recognition Catalog Expansion | Pending |
| #5 | Milestone 5: Archive Inspection | Pending |
| #6 | Milestone 6: Policy Configuration | Pending |
| #7 | Milestone 7: Authenticity Verification | Completed |
| #8 | Milestone 8: Operational Maturity | Pending |
| #9 | Milestone 9: AI Coding-Agent Instructions | Pending |
| #10 | Milestone 10: Definition of Done | Pending |
| #11 | Milestone 11: Standing Instruction | Pending |
| #12 | Milestone 12: Initial Implementation Checklist | Pending |
| #13 | Milestone 13: CI and Release Requirements | Pending |
| #15 | Milestone 15: Roadmap (Milestone 1) | Pending |
| #16 | Milestone 16: Roadmap (Milestone 2) | Pending |
| #17 | Milestone 17: Roadmap (Milestone 3) | Pending |

### Repository Structure

```text
fetchguard/
├── .github/                    # GitHub automation
│   ├── workflows/ci.yml       # CI: lint, test, build, coverage
│   └── workflows/release.yml  # Release: build, validate, publish
├── .mds                       # Production standards and conventions
├── LICENSE                    # MIT License
├── pyproject.toml             # Root package configuration
├── README.md                # This file
├── src/fetchguard/           # Core Python modules (8 files)
│   ├── __init__.py
│   ├── models.py             # Typed finding/report models
│   ├── hashing.py            # Streaming SHA-256 computation
│   ├── filetypes.py          # Magic signature format detection
│   ├── checksums.py          # SHA-256SUMS manifest parsing
│   ├── downloader.py         # HTTP streaming download (urllib)
│   ├── reporting.py          # Human-readable & JSON output
│   ├── cli.py                # argparse CLI (inspect/verify/fetch)
│   └── config.py             # TOML user configuration
├── tests/                    # Test suite (8 files)
│   ├── unit/                 # Unit tests (7 files)
│   │   ├── test_hashing.py
│   │   ├── test_filetypes.py
│   │   ├── test_checksums.py
│   │   ├── test_models.py
│   │   ├── test_cli.py
│   │   └── ...\n   └── ...\n   └── ...\n
│   └── integration/          # Integration tests (1 file)
│       └── test_cli.py
└── .github/workflows/         # GitHub Actions workflows
    ├── ci.yml               # CI: lint, test, build, coverage
    └── release.yml          # Release: build, validate, publish
        - name: Create GitHub Release
        uses: softprops/action-gh-release@c5428c7c0ba0489560e62c6d39b0d97e64d5e0f0
```

### CodeQL Security

- Alert #3 Fixed: softprops/action-gh-release pinned to commit SHA c5428c7c0ba0489560e62c6d39b0d97e64d5e0f0
- GitHub Issue #7: CodeQL Alert #3 tracking created and closed
- CodeQL scanning: Pass with pinned dependencies

### First Release

- Version: 0.1.0
- CHANGELOG.md: Documents all notable changes
- Git Tag: v0.1.0 marks the V1 Core Implementation release
- Package: Installable via pip install -e .

### Installation

```bash
# From PyPI (when published)
pip install fetchguard

# Or from source
PYTHONPATH=/path/to/fetchguard/src python -m fetchguard.cli inspect <file>
```

### Quick Start

```bash
# Inspect a file
fetchguard inspect ./downloads/installer.zip

# Verify against a known digest
fetchguard verify ./downloads/installer.zip --sha256 EXPECTED_DIGEST

# Download and verify
fetchguard fetch https://example.org/installer.zip \
  --output ./downloads/installer.zip \
  --sha256 EXPECTED_DIGEST

# JSON output
fetchguard inspect ./downloads/installer.zip --json
```

### Security Principles

1. Evidence before conclusions - Every result explains what was checked
2. Unknown is valid - Unsupported checks reported as UNKNOWN
3. Integrity ≠ authenticity - Hash match doesn't establish trustworthiness
4. Detection ≠ validation - Format detection doesn't prove safety
5. Offline-first - All local operations work without network access
6. Secure defaults - No auto-overwrite, no silent TLS downgrade
7. Reproducible behavior - Stable exit codes, JSON schema, documented behavior

### Citation

@misc{FetchGuard2026,
  title   = {FetchGuard: Production-Grade Python CLI for Download File Inspection},
  author  = {DeathLord07},
  year    = {2026},
  note    = {Production-grade Python 3.13 CLI that inspects downloaded files,
             detects format mismatches, verifies checksums, and reports integrity
             evidence without claiming files are safe}

### Contact & Support

- GitHub: https://github.com/DeathLord07/fetchguard
- Linear: Production roadmap tracking
- Issues: Use GitHub Issues for bug reports and feature requests
- Security: Report security vulnerabilities via the GitHub Security Advisory page
EOF
",