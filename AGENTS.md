# FetchGuard Agent Instructions

This is the repository-wide entry point for contributors and coding agents. The root `README.md` is user-facing product documentation; do not use it as the agent documentation index.

## Required Start

1. Read `docs/agent/INDEX.md` and follow its task-based reading order.
2. Read the applicable project context, standards, workflow, and reference documents before editing.
3. For any task that adds, moves, renames, or reorganizes files, read `docs/agent/reference/REPOSITORY_STRUCTURE.md` first.
4. Inspect relevant source, tests, configuration, and documentation.
5. Check the active branch and working-tree state. Do not work directly on `main`.
6. Check related GitHub issues and pull requests when the task concerns tracked work. Treat live tracker state as authoritative.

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

## Autonomous Repository Maintenance

Agents are expected to complete routine, directly related maintenance as part of the requested task. Do not wait for the user to separately ask for predictable follow-through.

- Choose file locations using `docs/agent/reference/REPOSITORY_STRUCTURE.md`. Inspect the current tree first and use its recommended paths.
- Apply the placement policy proactively. A reasonable, clearly justified exception is allowed; explain non-obvious structural choices in the final summary.
- When tracked paths or directory organization change, update `docs/agent/reference/REPOSITORY_STRUCTURE.md` in the same task.
- When agent documentation paths, categories, or navigation change, update `docs/agent/INDEX.md` and repair affected relative links in the same task.
- Update other documents when their links, instructions, or descriptions are affected. Do not mechanically edit unrelated Markdown files.
- Create a new top-level directory only for a meaningful, reusable category; create `scripts/` only when adding its first reusable project script.
- Check imports, tests, configuration, package discovery, and references affected by file moves.
- Verify the resulting tree and links, and run relevant checks before reporting completion.

Proceed with routine documentation synchronization, link repairs, and clearly justified placement decisions without asking for separate approval. Ask the user only when a decision materially affects architecture, public behavior, security, project direction, or has genuinely competing options that cannot be resolved from existing guidance.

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

- [ ] Changes are limited to the requested scope and justified supporting maintenance.
- [ ] Relevant tests and checks were run, with results reported accurately.
- [ ] Related documentation, placement guidance, and navigation are consistent.
- [ ] No secrets, generated artifacts, or unrelated changes were introduced.
- [ ] The final response identifies the branch, files changed, validation, and remaining limitations.
