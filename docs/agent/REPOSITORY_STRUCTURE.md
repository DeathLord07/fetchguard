# FetchGuard Repository Structure

## Verified Top-Level Layout

The Python package is at the repository root in `fetchguard/`. This project does not use a `src/fetchguard/` package path.

```text
fetchguard/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── workflows/
├── docs/
│   └── agent/
│       └── history/
├── fetchguard/
├── tests/
├── AGENTS.md
├── CHANGELOG.md
├── CONTEXT.md
├── README.md
├── SECURITY.md
├── SKILLS.md
├── STANDARD.md
└── pyproject.toml
```

This is a concise orientation, not a complete file listing. Confirm exact filenames from the current branch tree before relying on them.

## Package
The package directory is `fetchguard/`. The README documents modules for CLI handling, hashing, format recognition, checksum verification, downloading, configuration, models, and reporting. Confirm current module names and behavior from the source tree before editing.

## Tests
Automated tests are stored under `tests/`. Confirm the current unit/integration subdirectory layout from the repository tree; do not rely on historical test counts.

## GitHub Metadata
GitHub issue templates and workflow definitions are stored under `.github/`. The actual workflow files are authoritative for triggers, jobs, permissions, and validation commands.

## Structure Rules
- Keep application code in the existing root-level `fetchguard/` package unless a deliberate migration is approved.
- Keep automated tests under `tests/`.
- Keep agent documentation under `docs/agent/`.
- Keep GitHub templates and Actions definitions under `.github/`.
- Do not add generated caches, build artifacts, secrets, or local environment files to version control.
- Update this document when the repository tree changes, and verify it against the actual tree before marking a migration complete.
