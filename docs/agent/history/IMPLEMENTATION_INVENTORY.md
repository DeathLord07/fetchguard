# FetchGuard Implementation Inventory

## Core Modules

### models.py
- **Purpose**: Typed finding/report models with enums
- **Files involved**: src/fetchguard/models.py
- **Git evidence**: Git commit history shows model creation
- **Test evidence**: tests/unit/test_models.py
- **Known gaps**: None

### hashing.py
- **Purpose**: Streaming SHA-256 computation
- **Files involved**: src/fetchguard/hashing.py
- **Git evidence**: Git commit history shows hash computation creation
- **Test evidence**: tests/unit/test_hashing.py
- **Known gaps**: None

### filetypes.py
- **Purpose**: Magic signature format detection (50+ formats)
- **Files involved**: src/fetchguard/filetypes.py
- **Git evidence**: Git commit history shows format detection creation
- **Test evidence**: tests/unit/test_filetypes.py
- **Known gaps**: None

### checksums.py
- **Purpose**: SHA-256SUMS manifest parsing and verification
- **Files involved**: src/fetchguard/checksums.py
- **Git evidence**: Git commit history shows checksum parsing creation
- **Test evidence**: tests/unit/test_checksums.py
- **Known gaps**: None

### downloader.py
- **Purpose**: HTTP streaming download with timeouts and size limits
- **Files involved**: src/fetchguard/downloader.py
- **Git evidence**: Git commit history shows downloader creation
- **Test evidence**: None (download testing requires network)
- **Known gaps**: Network-dependent testing

### reporting.py
- **Purpose**: Human-readable and JSON output rendering
- **Files involved**: src/fetchguard/reporting.py
- **Git evidence**: Git commit history shows reporting creation
- **Test evidence**: Tests verify human-readable and JSON output
- **Known gaps**: None

### cli.py
- **Purpose**: argparse CLI (inspect/verify/fetch commands)
- **Files involved**: src/fetchguard/cli.py
- **Git evidence**: Git commit history shows CLI creation
- **Test evidence**: tests/unit/test_cli.py, tests/integration/test_cli.py
- **Known gaps**: None

### models.py
- **Purpose**: Typed finding/report models with enums
- **Files involved**: src/fetchguard/models.py
- **Git evidence**: Git commit history shows model creation
- **Test evidence**: tests/unit/test_models.py
- **Known gaps**: None

### config.py
- **Purpose**: TOML user configuration
- **Files involved**: src/fetchguard/config.py
- **Git evidence**: Git commit history shows config creation
- **Test evidence**: None
- **Known gaps**: None

## Test Files

### test_hashing.py
- **Purpose**: Unit tests for hashing module
- **Files involved**: tests/unit/test_hashing.py
- **Git evidence**: Git commit history shows test creation
- **Test evidence**: Tests pass for SHA-256 computation
- **Known gaps**: None

### test_filetypes.py
- **Purpose**: Unit tests for filetype detection
- **Files involved**: tests/unit/test_filetypes.py
- **Git evidence**: Git commit history shows test creation
- **Test evidence**: Tests verify format detection
- **Known gaps**: None

### test_checksums.py
- **Purpose**: Unit tests for checksums module
- **Files involved**: tests/unit/test_checksums.py
- **Git evidence**: Git commit history shows test creation
- **Test evidence**: Tests verify checksum verification
- **Known gaps**: None

### test_models.py
- **Purpose**: Unit tests for models module
- **Files involved**: tests/unit/test_models.py
- **Git evidence**: Git commit history shows test creation
- **Test evidence**: Tests verify model structures
- **Known gaps**: None

### test_cli.py
- **Purpose**: Unit tests for CLI module
- **Files involved**: tests/unit/test_cli.py
- **Git evidence**: Git commit history shows test creation
- **Test evidence**: Tests verify CLI output
- **Known gaps**: None

### test_cli.py (integration)
- **Purpose**: Integration tests for CLI
- **Files involved**: tests/integration/test_cli.py
- **Git evidence**: Git commit history shows test creation
- **Test evidence**: Tests verify CLI commands work
- **Known gaps**: Network-dependent tests

## Implementation Gaps

### Known Gaps
- Download testing requires network (download testing)
- CodeQL code scanning has .mds exclusion
- Some test files need network-dependent testing
- Some features pending (Milestones #4-17)

### Pending Features
- Milestone 4: Recognition Catalog Expansion
- Milestone 2: Checksum Verification
- Milestone 3: Safe Downloads
- Milestones #4-17: Roadmap milestones

### Known Limitations
- Format detection doesn't prove file safety
- Hash match doesn't establish authenticity
- Detection doesn't prove validation
- Some features require network access
- Some features pending milestones

### Future Implementation Plan
- Milestone 4: Recognition Catalog Expansion
- Milestone 2: Checksum Verification (already completed)
- Milestone 3: Safe Downloads (already completed)
- Milestones #4-17: Roadmap milestones
