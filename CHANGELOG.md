# Changelog

All notable changes to FetchGuard will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2024-01-05

### Added

- **V1 Core Implementation**: `fetchguard inspect` command
- **V1 Core Implementation**: `fetchguard verify --sha256` command
- **V1 Core Implementation**: `fetchguard verify` command (no digest)
- **V1 Core Implementation**: `fetchguard fetch` command with HTTP downloading
- **V1 Core Implementation**: `--version` and `--json` flags
- **V1 Core Implementation**: Exit codes 0/1/2/3
- **V1 Core Implementation**: JSON output support
- **V1 Core Implementation**: 8 core Python modules
- **V1 Core Implementation**: 8 test files
- **V1 Core Implementation**: Offline-first operation
- **V1 Core Implementation**: No file execution or safety claims

### Fixed

- **CodeQL Alert #3**: Pinned `softprops/action-gh-release` to commit SHA `c5428c7c0ba0489560e62c6d39b0d97e64d5e0f0`
- **CodeQL Alert #3**: Resolved `actions/unpinned-tag` vulnerability

### Security

- **CodeQL scanning**: Pass with pinned dependencies
- **Dependency review**: Pass
- **CodeQL queries**: `security-extended` configured

## [Unreleased]

### Added

- **V1 Core Documentation Updates**:
  - `docs/agent/history/IMPLEMENTATION_INVENTORY.md`: Milestone range updated `#5-17`
  - `docs/agent/history/OPEN_WORK.md`: `V1 Core Implementation Complete ✅` section added
  - `docs/agent/history/PRODUCTION_LOG.md`: `Production Documentation Update` entry added

### Fixed

- **GitHub Issue #7**: CodeQL Alert #3 tracking created
- **Linear outcomes**: out_0001 & out_0002 finalized
- **Git push**: Successfully pushed to `origin/main`

## Planned

- **Milestone 4**: Recognition Catalog Expansion
- **Milestone 5**: Archive Inspection
- **Milestone 6**: Policy Configuration
- **Milestone 7**: Authenticity Verification
- **Milestone 8**: Operational Maturity
- **Milestone 9**: AI Coding-Agent Instructions
- **Milestone 10**: Definition of Done