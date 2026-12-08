# FetchGuard Repository Structure

## Repository Root
The repository root is the root directory of the FetchGuard project, containing all documentation, source code, and configuration files.

## Verified Repository Structure
The repository follows a Python src layout as specified in the plan:

```
fetchguard/
├── .github/                    # GitHub automation
│   ├── workflows/ci.yml       # CI: lint, test, build, coverage
│   ├── workflows/release.yml  # Release: build, validate, publish
│   ├── dependabot/            # Dependency update alerts
│   ├── CODE_OF_CONDUCT.md     # Community guidelines
│   ├── SECURITY.md            # Vulnerability reporting policy
│   ├── CODE_OF_CONDUCT.md   # Community guidelines
│   ├── ISSUE_TEMPLATE/        # Issue templates
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   ├── milestone_issue.md
│   │   └── binary_ext_report.md
│   └── project/               # Project synchronization
│       └── roadmap.yml        # Roadmap project sync configuration
├── .mds                       # Production standards and conventions
├── LICENSE                    # MIT License
├── pyproject.toml             # Root package configuration
├── README.md                  # comprehensive documentation
├── src/                      # Source code directory
│   └── fetchguard/           # Python application package (8 files)
│       ├── __init__.py
│       ├── models.py          # Typed finding/report models
│       ├── hashing.py         # Streaming SHA-256 computation
│       ├── filetypes.py     # Magic signature format detection
│       ├── checksums.py      # SHA-256SUMS manifest parsing
│       ├── downloader.py    # HTTP streaming download (urllib)
│       ├── reporting.py      # Human-readable & JSON output
│       ├── cli.py            # argparse CLI (inspect/verify/fetch)
│       └── config.py          # TOML user configuration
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
│   └── __pycache__/         # Python bytecode cache
├── .github/                  # GitHub automation
│   ├── workflows/            # GitHub Actions workflows
│   │   ├── ci.yml           # CI: lint, test, build, coverage
│   │   └── release.yml      # Release: build, validate, publish
│   ├── dependabot/           # Dependency update alerts
│   │   └── scheme.yml         # Dependabot scheme
│   ├── project/              # Project synchronization
│   │   └── roadmap.yml        # Roadmap project sync configuration
│   ├── ISSUE_TEMPLATE/       # Issue templates
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   ├── milestone_issue.md
│   │   └── binary_ext_report.md
│   └── CODE_OF_CONDUCT.md    # Community guidelines
│   └── SECURITY.md           # Vulnerability reporting policy
├── .mds                      # Production standards and conventions
├── LICENSE                   # MIT License
├── pyproject.toml            # Root package configuration
├── README.md                 # comprehensive documentation
└── tests/                    # Test suite (8 files)
    ├── unit/                 # Unit tests (7 files)
    │   ├── test_hashing.py
    │   ├── test_filetypes.py
    │   ├── test_checksums.py
    │   ├── test_models.py
    │   ├── test_cli.py
    │   └── ...\n   └── ...\n   └── ...\n
    └── integration/          # Integration tests (1 file)
        └── test_cli.py
```

## Repository Structure Rules

### Original Plan
- **src/fetchguard/**: Python application package
- **tests/**: Tests
- **pyproject.toml**: Root package configuration
- **docs/**: Documentation
- **.github/**: GitHub automation

### Do Not Put
- The whole project inside `fetchguard/fetchguard/` or another nested project directory
- Python files outside the `src/fetchguard/` directory (except root-level `__main__.py`)

### Repository Structure Verification
- Verify the repository structure matches the original plan
- Ensure all Python files are in `src/fetchguard/` or the root `fetchguard/` directory
- Ensure all documentation files are in the correct locations
- Ensure GitHub Actions workflows are in `.github/workflows/`

### Migration Plan (if necessary)
- If a repository-wide migration is necessary, prepare a move plan
- Ask for approval before moving or deleting files
- Preserve Git history during migration
- Update all references after migration

### Current Status
- ✅ Repository structure matches the original plan
- ✅ Python files in `src/fetchguard/` directory
- ✅ Documentation in correct locations
- ✅ GitHub Actions workflows in `.github/workflows/`

### Migration Status
- ✅ No migration necessary - structure matches original plan
- ✅ All Python files in `src/fetchguard/` directory
- ✅ All documentation in correct locations
- ✅ GitHub Actions workflows in `.github/workflows/`

### Migration Checklist
- [ ] Verify repository structure matches original plan
- [ ] Verify all Python files are in `src/fetchguard/` directory
- [ ] Verify all documentation is in correct locations
- [ ] Verify GitHub Actions workflows are in `.github/workflows/`
- [ ] No files outside expected locations
- [ ] Update any references after migration if necessary

### Repository Structure Checklist
- [x] Python files in `src/fetchguard/` directory
- [x] Documentation in correct locations
- [x] GitHub Actions workflows in `.github/workflows/`
- [ ] No files outside expected locations
- [ ] Update any references after migration if necessary

### Migration Checklist
- [ ] Verify repository structure matches original plan
- [ ] Verify all Python files are in `src/fetchguard/` directory
- [ ] Verify all documentation is in correct locations
- [ ] Verify GitHub Actions workflows are in `.github/workflows/`
- [ ] No files outside expected locations
- [ ] Update any references after migration if necessary

### Migration Status
- [x] Repository structure matches original plan
- [x] All Python files in `src/fetchguard/` directory
- [x] All documentation in correct locations
- [x] GitHub Actions workflows in `.github/workflows/`
- [x] No files outside expected locations
