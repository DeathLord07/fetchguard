# FetchGuard Repository Structure

## Verified Repository Layout

The Python package is located at the repository root in `fetchguard/`. This project does not use a `src/fetchguard/` package path.

The following tree reflects the tracked files on the branch when this document was updated:

```text
fetchguard/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── binary_ext_report.md
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── milestone_issue.md
│   ├── dependabot/
│   │   └── scheme.yml
│   ├── project/
│   │   └── roadmap.yml
│   └── workflows/
│       ├── branch-protection-workflow.yml
│       ├── ci.yml
│       ├── codeql.yml
│       └── release.yml
├── docs/
│   └── agent/
│       ├── getting-started/
│       │   └── CONTEXT.md
│       ├── history/
│       │   ├── CHRONOLOGY.md
│       │   ├── DECISIONS.md
│       │   ├── OPEN_WORK.md
│       │   ├── PRODUCTION_LOG.md
│       │   └── VALIDATION_EVIDENCE.md
│       ├── reference/
│       │   ├── IMPLEMENTATION_INVENTORY.md
│       │   └── REPOSITORY_STRUCTURE.md
│       ├── standards/
│       │   └── STANDARD.md
│       ├── workflows/
│       │   ├── GITHUB_WORKFLOW.md
│       │   └── SKILLS.md
│       └── INDEX.md
├── fetchguard/
│   ├── __init__.py
│   ├── __main__.py
│   ├── authenticity.py
│   ├── checksums.py
│   ├── cli.py
│   ├── config.py
│   ├── downloader.py
│   ├── filetypes.py
│   ├── hashing.py
│   ├── models.py
│   └── reporting.py
├── tests/
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_cli.py
│   └── unit/
│       ├── __init__.py
│       ├── test_authenticity.py
│       ├── test_checksums.py
│       ├── test_cli.py
│       ├── test_filetypes.py
│       ├── test_hashing.py
│       └── test_models.py
├── .gitignore
├── AGENTS.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── README.md
├── SECURITY.md
├── pyproject.toml
└── test_stability.py
```

This is a snapshot of the tracked tree, not a guarantee that files remain unchanged. Confirm the active branch tree before relying on exact paths.

## Package

The package directory is `fetchguard/`. It contains the command-line entry points, format recognition, hashing, checksum verification, download handling, authenticity checks, configuration, data models, and reporting. Confirm current symbols and behavior in source before editing.

## Tests

Automated tests are stored under `tests/`, with unit and integration tests in their respective subdirectories. The root-level `test_stability.py` is also part of the test-related repository content. Confirm the current test tree and run the relevant suite rather than relying on historical test counts.

## GitHub Metadata and Automation

- `.github/ISSUE_TEMPLATE/` contains issue templates.
- `.github/dependabot/` contains Dependabot configuration.
- `.github/project/` contains project metadata.
- `.github/workflows/` contains GitHub Actions workflow definitions.

The actual YAML files and live GitHub configuration are authoritative for triggers, jobs, permissions, and validation status.

## Agent Documentation

Agent documentation is organized under `docs/agent/`:
- `INDEX.md`: navigation and task-based reading order
- `getting-started/`: project context
- `standards/`: engineering and production standards
- `workflows/`: agent skills and GitHub workflow
- `reference/`: repository structure and implementation inventory
- `history/`: chronology, decisions, open work, production log, and validation evidence

Start with `docs/agent/INDEX.md` when working on agent-facing documentation.

## Structure Rules

- Keep application code in the existing root-level `fetchguard/` package unless a deliberate migration is approved.
- Keep automated tests under `tests/`; retain root-level test modules where the project currently uses them.
- Keep agent documentation under `docs/agent/`.
- Keep GitHub templates, project metadata, dependency configuration, and Actions definitions under `.github/`.
- Do not add generated caches, build artifacts, secrets, or local environment files to version control.
- When the repository tree changes, update this document and `docs/agent/INDEX.md` as appropriate, then verify both against the actual tree.
