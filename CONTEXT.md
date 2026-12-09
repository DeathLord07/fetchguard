# FetchGuard Production Context

## Product Definition
FetchGuard is a Python 3.13 CLI tool that helps users determine whether a downloaded file matches its claimed format and any supplied integrity evidence. It reports evidence; it does not declare files safe.

## Approved Decisions
- **Format detection vs safety**: Format detection and safety validation are separate concepts; FetchGuard never declares files safe based on format detection alone.
- **Evidence before conclusions**: Every result explains what was checked and what evidence was used.
- **Unknown is valid**: Unsupported or inconclusive checks are reported as `UNKNOWN`, not silently treated as success or failure.
- **Integrity is not authenticity**: A hash match means the file matches the supplied digest; it does not establish who produced the file.
- **Detection is not validation**: A format detection can suggest a format; it does not prove that the file is well-formed or benign.
- **Offline-first**: Local inspection and hashing must work without network access.
- **Reproducible behavior**: Results, exit codes, and JSON output are stable, documented, and covered by tests.

## Current Verified Implementation State
- **inspect command**: Reports size, SHA-256, extension, detected format, and extension mismatch warnings
- **verify --sha256 command**: Verifies file against expected digest; reports PASS/FAIL with both digests
- **verify (no digest)**: Reports integrity not verified when no digest supplied
- **--version and --json flags**: Display version and machine-readable JSON output
- **Exit codes**: 0 (success), 1 (check fail), 2 (operation error), 3 (usage error)
- **8 core Python modules**: models.py, hashing.py, filetypes.py, checksums.py, downloader.py, reporting.py, cli.py, config.py
- **8 test files**: 7 unit tests + 1 integration test
- **JSON output**: Versioned and parseable
- **Agent Skills**: SKILLS.md documents agent integrations (Linear, GitHub, GitHub Actions, Sentry, Git) and challenging problems with solutions for efficient production work
- **Production Records**: OPEN_WORK.md, VALIDATION_EVIDENCE.md, and PRODUCTION_LOG.md maintain history and evidence of work completed
- **Exit codes**: Documented and tested
- **Downloading**: Uses limits, timeouts, temporary files, and cleanup
- **Expected checksums**: Verified before finalizing downloads
- **Existing files**: Not overwritten silently
- **Redirects**: Visible and sensitive URL data redacted by default
- **No file execution**: No file is executed, installed, or automatically extracted
- **CI**: Lint, typing, tests, and build checks pass

## Current Repository Structure
```
fetchguard/
├── .github/                    # GitHub Actions workflows
│   ├── workflows/ci.yml       # CI: lint, test, build, coverage
│   └── workflows/release.yml  # Release: build, validate, publish
├── .mds                       # Production standards and conventions
├── LICENSE                    # MIT License
├── pyproject.toml             # Package configuration
├── README.md                # This file
├── src/fetchguard/           # Python application package (8 files)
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
├── .mds                       # Production standards and conventions
├── LICENSE                    # MIT License
├── pyproject.toml             # Package configuration
├── README.md                # This file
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

## Completed Milestones with Evidence
- **#1**: V1 Core Implementation - inspect, verify, fetch commands working
- **#2**: Milestone 2: Checksum Verification - --sha256 and --checksums commands
- **#3**: Milestone 3: Safe Downloads - fetch command with HTTP downloading

## Incomplete Milestones
- **#6-17**: Roadmap milestones pending (Policy Configuration through Roadmap M3)

## Known Bugs and Limitations
- Format detection doesn't prove file safety
- Hash match doesn't establish authenticity
- Detection doesn't prove validation
- No file execution or extraction

## Current GitHub Issues and PRs
- **#1**: FetchGuard V1 Core Implementation ✅ COMPLETED
- **#2**: Milestone 2: Checksum Verification ✅ COMPLETED
- **#3**: Milestone 3: Safe Downloads ✅ COMPLETED
- **#4**: Milestone 4: Recognition Catalog Expansion ✅ COMPLETED
- **#5**: Milestone 5: Archive Inspection ✅ COMPLETED
- **#6-17**: Roadmap milestones pending

## Important Architecture Decisions
- **src/ layout**: Python application package in src/fetchguard/
- **Linear integration**: 17-issue roadmap tracking
- **GitHub Actions**: CI/CD workflows (ci.yml, release.yml)
- **Production standards**: .mds file with comprehensive guidelines
- **Security**: Evidence-based, never declares files safe
- **Offline-first**: All local operations work without network access

## Next Recommended Tasks
- Milestone 4: Recognition Catalog Expansion
- Milestone 5: Archive Inspection
- Milestone 6: Policy Configuration
- Continue roadmap milestones 4-17

## Historical Records
- Detailed history available in Linear issues #1-17
- Full chat history recorded in Linear Production Hub project
- CodeQL code scanning configuration with .mds exclusion
- GitHub Actions workflows documented

---

*For detailed history, see docs/agent/HISTORY/CHRONOLOGY.md*
