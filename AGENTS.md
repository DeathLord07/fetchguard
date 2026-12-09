# FetchGuard Agent Instructions

This is the repository-wide entry point for contributors and coding agents. The root `README.md` is user-facing product documentation; do not use it as the agent documentation index.

## Required Start
1. Read `docs/agent/INDEX.md` and follow its task-based reading order.
2. Read the applicable project context, standards, and workflow documents before editing.
3. Inspect relevant source, tests, configuration, and documentation.
4. Check the active branch and working-tree state. Do not work directly on `main`.
5. Check related GitHub issues and pull requests when the task concerns tracked work. Treat live tracker state as authoritative.

## Development and Safety Rules
- Prefer focused changes addressing bugs, security, performance, and stability.
- Add or update deterministic tests for changed behavior, including failure paths.
- Do not use external network services in tests unless explicitly mocked or isolated.
- Treat files, URLs, headers, manifests, and archive metadata as untrusted input.
- Never describe a file as safe merely because its extension, detected format, checksum, or scan result appears acceptable.
- Preserve `UNKNOWN` or inconclusive outcomes; do not convert missing evidence into a pass.
- Do not silently overwrite user files, disable TLS verification, execute downloads, or extract archives.
- Keep secrets and credentials out of logs and committed files.
- Follow `docs/agent/standards/STANDARD.md` for quality, security, testing, and release expectations.

## Documentation Editing
- Read `docs/agent/workflows/SKILLS.md` for Markdown editing and tool-use guidance.
- Use `lilmd` for targeted Markdown section operations when it is available and applicable.
- Do not claim that `lilmd` was used if it was not. If it is unavailable, obtain authorization before using another editing method.
- Keep documentation factual and consistent with the current repository. Mark unverified implementation, CI, issue, and milestone status as unverified.
- Keep historical records append-only where the record itself requires it; do not rewrite history to make an event appear different.

## Git Workflow
- Work on a task-specific branch created from the intended base branch.
- Never commit or push directly to `main`.
- Do not push or create a pull request unless the user or task explicitly requests it.
- Before committing, review the complete diff and run relevant validation.
- Use descriptive commit messages and report validation that could not be run.

## Documentation Maintenance Rule
Whenever an agent document is added, removed, renamed, or relocated:
1. Update `docs/agent/INDEX.md` so its navigation remains authoritative.
2. Update this file if the entry point or required reading instructions change.
3. Update every affected relative link and path reference.
4. Update `docs/agent/reference/REPOSITORY_STRUCTURE.md` whenever the repository layout changes.
5. Check the resulting links and tree. Do not edit unrelated files merely to keep every document touched.

## Completion Checklist
- [ ] Changes are limited to the requested scope.
- [ ] Relevant tests and checks were run, with results reported accurately.
- [ ] Related documentation and navigation are consistent.
- [ ] No secrets, generated artifacts, or unrelated changes were introduced.
- [ ] The final response identifies the branch, files changed, validation, and remaining limitations.
