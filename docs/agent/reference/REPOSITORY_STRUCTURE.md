# FetchGuard Repository Structure

## Verified Top-Level Layout

The Python package is at the repository root in `fetchguard/`. This project does not use a `src/fetchguard/` package path.

```text
fetchguard/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── dependabot/
│   ├── project/
│   └── workflows/
├── docs/
│   └── agent/
│       ├── getting-started/
│       ├── history/
│       ├── reference/
│       ├── standards/
│       └── workflows/
├── fetchguard/
├── tests/
│   ├── integration/
│   └── unit/
├── AGENTS.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── README.md
├── SECURITY.md
└── pyproject.toml
```

This is a concise orientation, not a complete file listing. Confirm exact filenames from the current branch tree before relying on them.

## Package
The package directory is `fetchguard/`. Confirm current module names and behavior from the source tree before editing.

## Tests
Automated tests are stored under `tests/`, with unit and integration tests in their respective subdirectories. Confirm the current tree rather than relying on historical test counts.

## GitHub Metadata
GitHub issue templates, project metadata, dependency automation, and workflow definitions are stored under `.github/`. The actual workflow files are authoritative for triggers, jobs, permissions, and validation commands.

## Agent Documentation
Agent documentation is organized under `docs/agent/`:
- `INDEX.md`: navigation and task-based reading order
- `getting-started/`: project context
- `standards/`: engineering and production standards
- `workflows/`: agent skills and GitHub workflow
- `reference/`: repository structure and implementation inventory
- `history/`: chronology, decisions, open work, production log, and validation evidence

## Structure Rules
- Keep application code in the existing root-level `fetchguard/` package unless a deliberate migration is approved.
- Keep automated tests under `tests/`.
- Keep agent documentation under `docs/agent/`.
- Keep GitHub templates and Actions definitions under `.github/`.
- Do not add generated caches, build artifacts, secrets, or local environment files to version control.
- When the repository tree changes, update this document and `docs/agent/INDEX.md`, then verify both against the actual tree.
