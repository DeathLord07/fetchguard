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
│       ├── improvement/
│       │   ├── AGENT_RETROSPECTIVES.md
│       │   ├── IMPROVEMENT_BACKLOG.md
│       │   ├── IMPROVEMENT_HISTORY.md
│       │   ├── IMPROVEMENT_SYSTEM.md
│       │   └── QUALITY_GATES.md
│       ├── skills/
│       │   ├── CONTINUOUS_IMPROVEMENT.md
│       │   ├── DOCUMENTATION.md
│       │   ├── GITHUB.md
│       │   ├── INTEGRATION_DISCOVERY.md
│       │   ├── LINEAR.md
│       │   ├── RESEARCH_TESTING.md
│       │   ├── SENTRY.md
│       │   ├── STACK_EXCHANGE.md
│       │   └── SKILLS.md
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
│       │   └── GITHUB_WORKFLOW.md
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

This is a snapshot of the tracked tree, not a guarantee that files remain unchanged. Confirm the active branch tree before relying on exact paths. The placement guidance below describes where future files should go; a recommended directory such as `scripts/` is created only when it has actual content.

## Agent File Placement Policy

Agents should use the existing repository structure as the default when adding files. These are recommended locations, not absolute restrictions. A different location is acceptable when there is a clear technical or organizational reason; explain that reason in the change summary. Agents should apply this policy proactively rather than asking the user to choose an ordinary file path.

### Default Locations

| File category | Recommended location | Guidance |
|---|---|---|
| Application Python modules | `fetchguard/` | Keep the package flat while modules remain cohesive and easy to navigate. |
| Unit tests | `tests/unit/` | Mirror the application module or feature structure. |
| Integration tests | `tests/integration/` | Mirror application areas where practical; test interactions across components. |
| Agent documentation | `docs/agent/` | Use the existing documentation categories. |
| User documentation | `docs/` | Keep user-facing guides separate from agent instructions. |
| GitHub workflows | `.github/workflows/` | Keep automation definitions here. |
| Issue templates | `.github/ISSUE_TEMPLATE/` | Follow existing template conventions. |
| Dependency automation | `.github/dependabot/` | Keep dependency update configuration here. |
| Project metadata | `.github/project/` | Keep GitHub project configuration here. |
| Build and tool configuration | Repository root or existing tool-specific configuration | Prefer the established configuration file; avoid duplicate configuration. |
| Reusable developer scripts | `scripts/` | Create this directory only when the first reusable project script is added. Do not create it empty. |
| Generated files and temporary output | Outside version control | Do not commit caches, build output, temporary files, or local environment data. |

### Python Package Growth

Keep application modules directly under `fetchguard/` while their responsibilities remain understandable and cohesive.

Consider introducing a subpackage when:
- Several modules form a distinct functional area.
- Related modules are difficult to discover in the flat package.
- A feature has enough internal structure to justify its own package.
- Module responsibilities or dependencies are becoming difficult to maintain independently.

Do not create subpackages merely to group a small number of files. Avoid speculative directory structures for features that do not exist.

When introducing a subpackage:
- Use a clear name based on its responsibility.
- Keep imports and public interfaces deliberate.
- Update affected tests and imports.
- Review packaging, CLI entry points, and documentation references.
- Update this document and the agent index where relevant.

### Test Organization

New tests should follow the application structure under `tests/`.

- Place isolated behavior tests in `tests/unit/`.
- Place tests involving interactions between components or external boundaries in `tests/integration/`.
- Group related tests by module or feature, mirroring application areas where practical.
- Keep test filenames descriptive and consistent with existing `test_*.py` naming.
- Do not add new root-level test modules when an appropriate test directory exists. Existing root-level test files may remain until a deliberate, justified move is made.

When application code is reorganized, review whether its tests should mirror the new structure. Avoid moving unrelated tests unnecessarily.

### Documentation Placement

Use the existing `docs/agent/` categories:

- `getting-started/`: stable project context and onboarding.
- `standards/`: engineering, security, testing, and quality requirements.
- `workflows/`: repeatable repository procedures.
- `skills/`: skill index and integration-specific or workflow-specific agent instructions.
- `improvement/`: improvement process, backlog, quality gates, retrospectives, and adopted-improvement history.
- `reference/`: repository structure, inventories, and technical reference material.
- `history/`: chronology, decisions, open work, and validation records.

Add a new documentation category only when the subject does not fit the existing categories and is expected to remain a distinct area.

Keep `README.md` user-facing. Do not turn it into an agent instruction index.

### New Top-Level Directories

New top-level directories are acceptable when they represent a meaningful, reusable category of repository content.

Before creating one:
- Check whether an existing directory already serves the purpose.
- Prefer extending an established location when responsibilities are related.
- Avoid directories containing only one file unless that file establishes a meaningful organizational boundary.
- Explain why the new directory is needed and what belongs in it.

Do not create top-level directories for temporary work, generated output, personal tooling, or speculative future features. Agents may create a justified directory without asking for routine user approval; explain non-obvious structural decisions in the change summary.

### File and Directory Naming

- Follow the naming conventions already used in the target directory.
- Use descriptive names that communicate a file's responsibility.
- Keep Python module names lowercase with underscores where needed.
- Use the existing `test_*.py` convention for tests.
- Avoid vague names such as `misc`, `stuff`, or `new`.
- Avoid duplicate files that serve the same purpose.

### Required Agent Checks and Autonomous Maintenance

Before adding or moving files, agents should:

1. Inspect the current branch tree and relevant existing files.
2. Identify the existing directory that best fits the file.
3. Check for an existing file or module with the same responsibility.
4. Follow the default placement guidance or choose and explain a justified exception.
5. Create new directories only when actual content requires them.
6. Update `REPOSITORY_STRUCTURE.md` whenever tracked paths or directory organization change.
7. Update `docs/agent/INDEX.md` whenever relevant navigation, categories, or agent documentation paths change.
8. Update affected relative links, imports, tests, configuration, and references.
9. Verify the resulting tree, documentation links, and relevant checks.

These maintenance steps are part of completing the requested work. Agents should perform them in the same task without waiting for a separate user request. Do not ask the user to approve routine documentation synchronization, link repairs, or a clearly justified file location. Ask only when the choice changes public behavior, creates meaningful architectural or security risk, conflicts with an explicit project decision, or has materially different viable approaches.

Use qualitative judgment when deciding whether a module, directory, or document has become too large or difficult to maintain. Prefer clear responsibilities and discoverability over arbitrary file-count or line-count limits.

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
- `skills/`: automatic integration discovery and modular skill instructions
- `improvement/`: continuous engineering improvement records
- `getting-started/`: project context
- `standards/`: engineering and production standards
- `workflows/`: repeatable repository workflows
- `skills/`: skill index and integration-specific or workflow-specific agent instructions
- `improvement/`: continuous engineering improvement records
- `reference/`: repository structure and implementation inventory
- `history/`: chronology, decisions, open work, production log, and validation evidence

Start with `docs/agent/INDEX.md` when working on agent-facing documentation or repository organization.

## Structure Rules

- Keep application code in the existing root-level `fetchguard/` package unless a deliberate migration is justified.
- Keep automated tests under `tests/`; mirror application areas across unit and integration test directories where practical.
- Keep agent documentation under `docs/agent/`.
- Keep GitHub templates, project metadata, dependency configuration, and Actions definitions under `.github/`.
- Do not add generated caches, build artifacts, secrets, or local environment files to version control.
- When the repository tree changes, update this document and `docs/agent/INDEX.md` as appropriate, then verify both against the actual tree.
