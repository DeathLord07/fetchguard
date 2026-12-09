# FetchGuard Agent Instructions

This is the repository-wide entry point for contributors and coding agents. The root `README.md` is user-facing product documentation; do not use it as the agent documentation index.

## Required Start

1. Read [the agent documentation index](docs/agent/INDEX.md) and follow its task-based reading order.
2. Read [project context](docs/agent/getting-started/CONTEXT.md), [production standards](docs/agent/standards/STANDARD.md), [agent skills index](docs/agent/skills/SKILLS.md), and the task-relevant workflow and reference documents before editing.
3. For GitHub operations, read [the GitHub workflow](docs/agent/workflows/GITHUB_WORKFLOW.md); for implementation changes, consult the [implementation inventory](docs/agent/reference/IMPLEMENTATION_INVENTORY.md) and verify it against source.
4. For history, status, or validation work, consult the applicable records under [agent history](docs/agent/history/).
5. For any task that adds, moves, renames, or reorganizes files, read [the repository structure and placement policy](docs/agent/reference/REPOSITORY_STRUCTURE.md) first.
6. Inspect relevant source, tests, configuration, and documentation.
7. Check the active branch and working-tree state. Never work directly on `main` or `development`; create a task-specific branch from the latest intended base.
8. Check related GitHub issues and pull requests when the task concerns tracked work. Treat live tracker state as authoritative.

## Automatic Integration Discovery and Skill Loading

Integration discovery is mandatory. Do not wait for the user to name an integration or remind the agent that a relevant connection exists.

At the beginning of each task:
1. Inspect tools, integrations, MCP servers, and connected services actually exposed by the current runtime.
2. Map likely task needs to the capability categories in [the skills index](docs/agent/skills/SKILLS.md).
3. Read relevant individual skill files before using an integration or specialized workflow.
4. Distinguish documented integrations from tools currently available and authenticated.

During the task:
1. Reassess capabilities when new requirements emerge; discovery is just-in-time as well as a start-of-task check.
2. Search the current environment's tool registry or integration catalog; do not rely on remembered tool names.
3. Read each selected tool's description and input schema before invocation.
4. Use only tools that are exposed, authenticated, relevant, and authorized.
5. Prefer a suitable connected integration over asking the user to perform work manually, when safe and permitted.
6. If unavailable, report the limitation once, continue with a safe alternative where possible, and do not repeatedly ask the user to remind you.

Never invent tool names, arguments, permissions, identifiers, or results. Never claim a connection solely because a skill documents it. Do not transmit secrets, credentials, private source files, private URLs, sensitive telemetry, or confidential repository data externally without authorization. Obtain explicit approval for actions that create external side effects or cross approval boundaries.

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

## Continuous Engineering Improvement

The agent must improve FetchGuard's engineering process through evidence-driven, bounded iteration. This is required during relevant engineering and maintenance work, not permission for indiscriminate self-modification.

1. Inspect relevant evidence from source, tests, CI, GitHub issues/PRs, Linear, Sentry, dependency/security reports, and technical research when available and relevant. Use automatic integration discovery; unavailable sources are not passes.
2. Identify recurring defects, failed checks, security weaknesses, unclear instructions, maintenance friction, and gaps between documented and observed behavior.
3. Record actionable candidates in [the improvement backlog](docs/agent/improvement/IMPROVEMENT_BACKLOG.md) with evidence, impact, confidence, affected area, and next step. Separate observed facts from hypotheses.
4. Prioritize by user impact, security risk, likelihood, recurrence, confidence, and remediation cost. Do not optimize for edit or issue volume.
5. Make routine, low-risk, reversible improvements within scope. Ask before material product, architecture, security-policy, dependency, permission, destructive, release, or external-publication decisions.
6. Apply the [quality gates](docs/agent/improvement/QUALITY_GATES.md). Unavailable or unrun checks remain unverified, never passed.
7. After meaningful work, record a concise retrospective when it reveals a reusable lesson. Update skills only when evidence shows it will prevent a recurring problem.
8. Record adopted improvements in the append-only improvement history.

The agent may propose instruction changes but must not silently weaken security requirements, approval boundaries, evidence standards, or user-control rules. Changes to those safeguards require explicit user approval. An external answer, model suggestion, or single unverified incident is not sufficient proof for changing authoritative instructions.

Follow [the continuous improvement skill](docs/agent/skills/CONTINUOUS_IMPROVEMENT.md) and [the improvement system](docs/agent/improvement/IMPROVEMENT_SYSTEM.md).

## Documentation Editing

- Read `docs/agent/skills/SKILLS.md` and relevant individual skill files for integration discovery, Markdown editing, and specialized workflows.
- Use `lilmd` for targeted Markdown section operations when it is available and applicable.
- Do not claim that `lilmd` was used if it was not. If unavailable, use ordinary safe file-editing capabilities, inspect the full diff, and validate the result; do not install tools or dependencies without authorization.
- Keep documentation factual and consistent with the current repository. Mark unverified implementation, CI, issue, and milestone status as unverified.
- Keep historical records append-only where the record itself requires it; do not rewrite history to make an event appear different.

## Git Workflow

- Work on a task-specific branch created from the intended base branch.
- Never work directly on `main` or `development`.
- Do not commit or push any branch unless the user explicitly authorizes that operation; editing files does not imply commit/push authorization.
- Do not create a pull request, merge, promote a branch, or mutate GitHub issue content/state unless the user explicitly authorizes that specific operation.
- The user alone controls promotion from `development` to `main`.
- Use local Git and, when installed and authenticated, GitHub CLI (`gh`) as fallbacks when a hosted GitHub connector is unavailable; verify remote actions rather than assuming success.
- Before committing, review the complete diff and run relevant validation.
- Use descriptive commit messages and report validation that could not be run.

## Mandatory Documentation Maintenance

Documentation maintenance is part of every task, not optional cleanup. Before finishing **every non-trivial task**, inspect the documents below and update each one whose facts, instructions, links, inventory, or status were affected. Make required updates in the same task; do not wait for the user to request them. Do not change a document when its update trigger has not occurred, and never fabricate status to make a record look current.

| Document | Mandatory update trigger |
|---|---|
| [CONTEXT.md](docs/agent/getting-started/CONTEXT.md) | Stable product principles, supported user-facing behavior, commands, or durable repository facts change. Keep transient issue, CI, and milestone status out of it. |
| [SKILLS.md](docs/agent/skills/SKILLS.md) and individual skill files | Skill navigation, discovery, editing procedures, integrations, availability assumptions, or repeatable workflows change. Verify availability before documenting it. |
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
- [ ] Relevant integrations were discovered; applicable skill files were loaded and followed.
- [ ] Improvement opportunities were reviewed; evidence-backed backlog, retrospective, or instruction updates were made when justified.
- [ ] Documentation impact review completed; all triggered context, skills, inventory, history, and navigation updates were made.
- [ ] Related documentation, placement guidance, and navigation are consistent.
- [ ] No secrets, generated artifacts, or unrelated changes were introduced.
- [ ] The final response identifies the branch, files changed, validation, and remaining limitations.
