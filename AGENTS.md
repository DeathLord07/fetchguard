# FetchGuard Agent Instructions

This is the repository-wide entry point for contributors and coding agents. The root `README.md` is user-facing product documentation; do not use it as the agent documentation index.

## Required Start

1. Read [the agent documentation index](docs/agent/INDEX.md) and follow its task-based reading order.
2. Read [project context](docs/agent/getting-started/CONTEXT.md), [production standards](docs/agent/standards/STANDARD.md), [agent skills and tooling](docs/agent/workflows/SKILLS.md), and the task-relevant workflow and reference documents before editing.
3. For GitHub operations, read [the GitHub workflow](docs/agent/workflows/GITHUB_WORKFLOW.md); for implementation changes, consult the [implementation inventory](docs/agent/reference/IMPLEMENTATION_INVENTORY.md) and verify it against source.
4. For history, status, or validation work, consult the applicable records under [agent history](docs/agent/history/).
5. For any task that adds, moves, renames, or reorganizes files, read [the repository structure and placement policy](docs/agent/reference/REPOSITORY_STRUCTURE.md) first.
6. Inspect relevant source, tests, configuration, and documentation.
7. Check the active branch and working-tree state. Do not work directly on `main`.
8. Check related GitHub issues and pull requests when the task concerns tracked work. Treat live tracker state as authoritative.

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

## Mandatory Documentation Maintenance

Documentation maintenance is part of every task, not optional cleanup. Before finishing **every non-trivial task**, inspect the documents below and update each one whose facts, instructions, links, inventory, or status were affected. Make required updates in the same task; do not wait for the user to request them. Do not change a document when its update trigger has not occurred, and never fabricate status to make a record look current.

| Document | Mandatory update trigger |
|---|---|
| [CONTEXT.md](docs/agent/getting-started/CONTEXT.md) | Stable product principles, supported user-facing behavior, commands, or durable repository facts change. Keep transient issue, CI, and milestone status out of it. |
| [SKILLS.md](docs/agent/workflows/SKILLS.md) | Agent tools, editing procedures, integrations, availability assumptions, or repeatable agent workflow changes. Verify tool availability before documenting it. |
| [STANDARD.md](docs/agent/standards/STANDARD.md) | Engineering, security, testing, quality, compatibility, or release requirements change. |
| [GITHUB_WORKFLOW.md](docs/agent/workflows/GITHUB_WORKFLOW.md) | Branch, commit, review, issue, pull-request, or GitHub operating procedures change. |
| [INDEX.md](docs/agent/INDEX.md) | Agent documents or categories are added, removed, renamed, moved, or task navigation changes. |
| [REPOSITORY_STRUCTURE.md](docs/agent/reference/REPOSITORY_STRUCTURE.md) | Any tracked file path or directory organization changes. Keep the documented tree synchronized with the actual branch. |
| [IMPLEMENTATION_INVENTORY.md](docs/agent/reference/IMPLEMENTATION_INVENTORY.md) | Application modules, important responsibilities, or test inventory changes. Verify against current source and tests. |
| [DECISIONS.md](docs/agent/history/DECISIONS.md) | A durable project decision is explicitly made or changed. Record date, rationale, and supporting issue or commit; do not silently rewrite prior decisions. |
| [OPEN_WORK.md](docs/agent/history/OPEN_WORK.md) | Work is confirmed as unresolved and has a traceable issue, decision, or owner, or its completion is verified. Check live trackers; do not copy stale status. |
| [PRODUCTION_LOG.md](docs/agent/history/PRODUCTION_LOG.md) | Append a dated entry at completion of each meaningful implementation, maintenance, release, or operational task. This file is append-only: add new entries at the end and never rewrite or delete prior entries. |
| [VALIDATION_EVIDENCE.md](docs/agent/history/VALIDATION_EVIDENCE.md) | Tests, lint, type checks, builds, or CI checks are actually executed and their results observed. Record exact commands, environment, commit/branch, outcomes, and checks not run. Never record inferred or unobserved results. |
| [CHRONOLOGY.md](docs/agent/history/CHRONOLOGY.md) | A significant project phase, release, or milestone warrants a dated historical summary. Do not add routine task entries here. |

At task start, identify which triggers may apply. Before completion, perform a documentation impact review against this table and state which records were updated or intentionally left unchanged. Keep updates focused; do not mechanically touch every file. Update affected relative links and path references in the same task, then verify links and the documented tree. `PRODUCTION_LOG.md` is append-only even when other documents need correction.

## Completion Checklist

- [ ] Changes are limited to the requested scope and justified supporting maintenance.
- [ ] Relevant tests and checks were run, with results reported accurately.
- [ ] Documentation impact review completed; all triggered context, skills, inventory, history, and navigation updates were made.
- [ ] Related documentation, placement guidance, and navigation are consistent.
- [ ] No secrets, generated artifacts, or unrelated changes were introduced.
- [ ] The final response identifies the branch, files changed, validation, and remaining limitations.
