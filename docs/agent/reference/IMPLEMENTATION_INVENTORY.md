# FetchGuard Implementation Inventory

This inventory is an orientation aid. File existence and behavior must be confirmed against the current branch before making implementation claims.

For new files, package growth, mirrored test placement, and documentation synchronization, use the [repository structure and agent file placement policy](REPOSITORY_STRUCTURE.md).

## Python Package

The package is located at `fetchguard/` (root-level package layout).

| Area | Responsibility described by project documentation |
|---|---|
| `models.py` | Finding and report data models |
| `hashing.py` | SHA-256 hashing |
| `filetypes.py` | File-format recognition |
| `checksums.py` | Checksum-manifest parsing and verification |
| `downloader.py` | Download handling |
| `reporting.py` | Human-readable and JSON reports |
| `cli.py` | Command-line interface |
| `config.py` | Configuration |

Confirm exact filenames, symbols, and current behavior in source. The table describes documented responsibilities, not a fresh code review.

## Tests

Tests are located under `tests/`. The README and historical inventory describe unit and integration tests, but test counts and current coverage are not asserted here. Inspect the current test tree and run the suite for verified results. New tests should mirror application areas under `tests/unit/` and `tests/integration/` as described in the [placement policy](REPOSITORY_STRUCTURE.md).

## Evidence Rules
- A source file existing does not prove its behavior is correct.
- A test file existing does not prove the test currently passes.
- A historical validation result does not prove the current branch passes.
- Record test commands, environment, date, and observed result in `VALIDATION_EVIDENCE.md`.
- Keep known gaps separate from confirmed defects.

## Pending Implementation

Use current GitHub Issues and pull requests to determine pending feature work. Do not infer milestone completion from this inventory or copy stale roadmap statuses into it.
