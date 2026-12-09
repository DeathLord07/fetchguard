# FetchGuard Agent Instructions

## Purpose
These instructions define the repository workflow for contributors and coding agents. Product behavior and security principles are documented in `README.md` and `STANDARD.md`.

## Before Making Changes
1. Read `CONTEXT.md`, `STANDARD.md`, and this file.
2. Inspect the relevant source, tests, configuration, and documentation before editing.
3. Check the current branch and working-tree state. Do not work directly on `main`.
4. Check related GitHub issues and pull requests when the task concerns tracked work. Treat tracker status as authoritative; do not infer it from old documentation.
5. Identify all documents that describe the behavior being changed and keep them consistent.

## Development Rules
- Prefer focused changes that address bugs, security, performance, and stability before adding unrelated features.
- Add or update deterministic tests for changed behavior, including failure paths.
- Do not use external network services in tests unless the test explicitly mocks or isolates them.
- Treat files, URLs, headers, manifests, and archive metadata as untrusted input.
- Never describe a file as safe merely because its extension, detected format, checksum, or scan result appears acceptable.
- Preserve `UNKNOWN` or inconclusive outcomes; do not convert missing evidence into a pass.
- Do not silently overwrite user files, disable TLS verification, execute downloads, or extract archives.
- Keep secrets and credentials out of logs and committed files.
- Follow `STANDARD.md` for quality, security, testing, and release expectations.

## Markdown Documentation
- Read `SKILLS.md` for the repository's Markdown editing workflow.
- Use `lilmd` for targeted Markdown section operations when it is available and applicable.
- Do not claim that `lilmd` was used if it was not available. If it is unavailable, request authorization before using another editing method.
- Keep documentation factual, concise, and consistent with the current repository. Mark unverified implementation, CI, issue, and milestone status as unverified rather than guessing.
- Keep historical records append-only where the record itself requires it; do not rewrite history to make it appear that an event occurred differently.

## Git Workflow
- Work on a task-specific branch created from the intended base branch.
- Never commit or push directly to `main`.
- Do not push or create a pull request unless the user or task explicitly requests it.
- Before committing, review the complete diff and run the relevant validation.
- Use descriptive commit messages. Report any validation that could not be run.

## Completion Checklist
- [ ] Changes are limited to the requested scope.
- [ ] Relevant tests and checks were run, with results reported accurately.
- [ ] Related documentation is consistent.
- [ ] No secrets, generated artifacts, or unrelated changes were introduced.
- [ ] The final response identifies the branch, files changed, validation, and any remaining limitations.

## Repository Documentation Map
- `README.md`: user-facing product overview and usage.
- `CONTEXT.md`: concise project context and verified repository facts.
- `STANDARD.md`: engineering and production standards.
- `SKILLS.md`: agent tooling and integration guidance.
- `docs/agent/REPOSITORY_STRUCTURE.md`: repository layout.
- `docs/agent/GITHUB_WORKFLOW.md`: GitHub workflow reference.
- `docs/agent/PRODUCTION_STANDARD.md`: pointer to the canonical standards.
- `docs/agent/history/`: dated history, decisions, implementation inventory, open work, and validation evidence.
