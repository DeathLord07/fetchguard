# FetchGuard Project Context

## Product
FetchGuard is a Python command-line tool for inspecting files and reporting format and integrity evidence. It reports findings; it does not guarantee that a file is safe, benign, authentic, or valid.

## Core Principles
- Evidence precedes conclusions.
- An unsupported or inconclusive check remains unknown.
- A hash match establishes equality with the supplied digest, not publisher identity or authenticity.
- Format detection is not full format validation or malware analysis.
- Local inspection and hashing should work offline.
- Downloads must use bounded streaming, explicit timeouts, TLS verification, safe temporary-file handling, and cleanup.
- Existing destination files must not be overwritten without explicit authorization.

## User-Facing Commands
The README documents these commands:
- `fetchguard inspect FILE`
- `fetchguard verify FILE`, with optional SHA-256 or checksum-manifest evidence
- `fetchguard fetch URL --output FILE`
- `fetchguard --version`

Refer to the root `README.md` and the CLI help for current command options and output semantics.

## Repository Layout
The Python package is located at `fetchguard/` at the repository root. It is not located at `src/fetchguard/`.

The repository also contains:
- `tests/` for automated tests
- `.github/` for GitHub templates and automation
- `docs/agent/` for agent and production documentation
- `pyproject.toml` for Python project configuration
- Root-level `README.md` and `SECURITY.md` for user-facing project documentation

See [the repository structure and file placement policy](../reference/REPOSITORY_STRUCTURE.md) for recommended paths, package growth guidance, test organization, and agent maintenance duties. Agents adding or moving files should consult that reference before choosing a path and update the structure reference and index as applicable.

## Implementation and Status
This file intentionally does not assert current CI results, test counts, release status, issue states, or milestone completion. Those facts change over time and must be checked against live repository files, workflow runs, releases, and issue trackers.

The README describes the currently documented user-facing behavior. Treat claims about internal implementation details as requiring source inspection before relying on them.

## Documentation Sources
- Root `README.md`: user-facing behavior and usage
- [Production standards](../standards/STANDARD.md): engineering, security, testing, and release standards
- Root `AGENTS.md`: contributor and coding-agent workflow
- [Agent skills](../workflows/SKILLS.md): agent tools and integration guidance
- [Agent documentation index](../INDEX.md): navigation and task-based reading order
- [Repository structure](../reference/REPOSITORY_STRUCTURE.md): file placement and structure maintenance policy
- `../history/`: historical records and validation evidence

Update this file when stable product principles or repository facts change. Do not use it as a substitute for current issue or CI status.
