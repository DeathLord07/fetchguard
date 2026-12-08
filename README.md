# FetchGuard

## 📦 Production-Grade Python 3.13 CLI for Download File Inspection

**FetchGuard** helps users determine whether a downloaded file matches its claimed format and any supplied integrity evidence—without claiming files are safe.

### 🚨 Critical Philosophy

FetchGuard **reports evidence; it does not declare files safe**. All results separate these concepts:

- **Format detection** ≠ **Safety validation**
- **Hash match** ≠ **Authenticity verification**
- **Extension recognition** ≠ **File safety**

### ✅ V1 Core Features (Completed)

| Command | Description |
|---------|-------------|
| `fetchguard inspect FILE` | Reports size, SHA-256, extension, detected format, extension mismatch warnings |
| `fetchguard verify --sha256 DIGEST FILE` | Verifies file against expected digest; reports PASS/FAIL with both digests |
| `fetchguard verify FILE` | Reports integrity not verified when no digest supplied |
| `fetchguard --version` | Displays installed version |
| `fetchguard --json FILE` | Machine-readable JSON output with versioned schema |

### 📋 Production Roadmap (17 Milestones)

All roadmap tracking is maintained in **Linear** issues #1-17:

| Issue # | Title | Status |
|---------|-------|--------|
| #1 | FetchGuard V1 Core Implementation | ✅ Completed |
| #2 | Milestone 2: Checksum Verification | ✅ Completed |
| #3 | Milestone 3: Safe Downloads | ✅ Completed |
| #4 | Milestone 4: Recognition Catalog Expansion | Pending |
| #5 | Milestone 5: Archive Inspection | Pending |
| #6 | Milestone 6: Policy Configuration | Pending |
| #7 | Milestone 7: Authenticity Verification | ✅ Completed |
| #8 | Milestone 8: Operational Maturity | Pending |
| #9 | Milestone 9: AI Coding-Agent Instructions | Pending |
| #10 | Milestone 10: Definition of Done | Pending |
| #11 | Milestone 11: Standing Instruction | Pending |
| #12 | Milestone 12: Initial Implementation Checklist | Pending |
| #13 | Milestone 13: CI and Release Requirements | Pending |
| #14 | Milestone 14: Roadmap (Milestone 0) | Pending |
| #15 | Milestone 15: Roadmap (Milestone 1) | Pending |
| #16 | Milestone 16: Roadmap (Milestone 2) | Pending |
| #17 | Milestone 17: Roadmap (Milestone 3) | Pending |

### 📁 Repository Structure

```
fetchguard/
├── .github/                    # GitHub Actions workflows
│   ├── workflows/ci.yml       # CI: lint, test, build, coverage
│   └── workflows/release.yml  # Release: build, validate, publish
├── .mds                       # Production standards and conventions
├── LICENSE                    # MIT License
├── pyproject.toml             # Package configuration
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
│   │   └── ...
│   └── integration/          # Integration tests (1 file)
│       └── test_cli.py
└── .github/workflows/         # GitHub Actions workflows
```

### 🔗 Integrations

| Integration | Status | Purpose |
|-------------|--------|---------|
| **Linear** | ✅ Active | 17-issue roadmap tracking, production milestone tracking |
| **GitHub** | ✅ Active | CI/CD workflows, releases, issue tracking, PR management |
| **Sentry** | 📄 Documented | Error tracking via GitHub Issues integration |

### 📦 Installation

```bash
# From PyPI (when published)
pip install fetchguard

# Or from source
PYTHONPATH=/path/to/fetchguard/src python -m fetchguard.cli inspect <file>
```

### 📖 Quick Start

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

### 📄 Production Standards (.mds)

Detailed production standards are maintained in `.mds`, covering:

- Code quality and error handling
- Security standards and requirements
- Testing standards (unit, integration, security-focused)
- Compatibility standards (Python versions, dependencies)
- Documentation standards (README, SECURITY, CONTRIBUTING, CHANGELOG)
- Release requirements (CI checks, release checks)
- Milestone roadmap with current status
- Integration strategies (Linear + GitHub)
- Production improvement ideas

### 🛡️ Security Principles

1. **Evidence before conclusions** - Every result explains what was checked
2. **Unknown is valid** - Unsupported checks reported as `UNKNOWN`
3. **Integrity ≠ authenticity** - Hash match doesn't establish trustworthiness
4. **Detection ≠ validation** - Format detection doesn't prove safety
5. **Offline-first** - All local operations work without network access
6. **Secure defaults** - No auto-overwrite, no silent TLS downgrade
7. **Reproducible behavior** - Stable exit codes, JSON schema, documented behavior

### 📄 Citation

```
@misc{FetchGuard2026,
  title   = {FetchGuard: Production-Grade Python CLI for Download File Inspection},
  author  = {DeathLord07},
  year    = {2026},
  note    = {Production-grade Python 3.13 CLI that inspects downloaded files,
             detects format mismatches, verifies checksums, and reports integrity
             evidence without claiming files are safe}
}
```

### 📬 Contact & Support

- **GitHub**: https://github.com/DeathLord07/fetchguard
- **Linear**: Production roadmap tracking
- **Issues**: Use GitHub Issues for bug reports and feature requests
- **Security**: Report security vulnerabilities via the GitHub Security Advisory page
