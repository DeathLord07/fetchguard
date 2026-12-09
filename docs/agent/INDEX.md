# FetchGuard Agent Documentation Index

This is the authoritative navigation map for coding agents. The root `README.md` is for users; this file is the index for agent-facing documentation. Start here after reading the root `AGENTS.md`.

## Task-Based Reading Order

| Task | Read |
|---|---|
| Any repository change | Root `AGENTS.md`, this index, then the relevant source and tests |
| Add, move, rename, or organize files | [Repository structure and file placement policy](reference/REPOSITORY_STRUCTURE.md), then inspect the current branch tree |
| Understand product behavior and verified project facts | [Project context](getting-started/CONTEXT.md), then root `README.md` |
| Change code, tests, security behavior, or release process | [Production standards](standards/STANDARD.md) |
| Edit Markdown or use agent integrations | [Agent skills index](skills/SKILLS.md), then the relevant skill file |
| Change branches, commits, issues, or pull requests | [GitHub workflow](workflows/GITHUB_WORKFLOW.md) |
| Understand repository paths and future file placement | [Repository structure](reference/REPOSITORY_STRUCTURE.md) |
| Inspect the documented source/test inventory | [Implementation inventory](reference/IMPLEMENTATION_INVENTORY.md) |
| Review historical decisions or project events | Relevant files under [history](history/) |
| Check recorded validation | [Validation evidence](history/VALIDATION_EVIDENCE.md), then verify current branch results independently |
| Improve engineering processes or agent workflows | [Continuous improvement system](improvement/IMPROVEMENT_SYSTEM.md), backlog, and quality gates |

## Document Catalog

### Getting started
- [CONTEXT.md](getting-started/CONTEXT.md) — product principles, stable project facts, commands, and context.

### Standards
- [STANDARD.md](standards/STANDARD.md) — engineering quality, security, testing, compatibility, documentation, and release requirements.

### Workflows
- [GITHUB_WORKFLOW.md](workflows/GITHUB_WORKFLOW.md) — GitHub contribution and repository workflow.

### Skills
- [SKILLS.md](skills/SKILLS.md) — skill directory, automatic discovery, and loading rules.
- Individual integration and workflow instructions are under [skills](skills/).

### Improvement system
- [IMPROVEMENT_SYSTEM.md](improvement/IMPROVEMENT_SYSTEM.md) — evidence-driven improvement process.
- [IMPROVEMENT_BACKLOG.md](improvement/IMPROVEMENT_BACKLOG.md) — evidence-backed candidates.
- [QUALITY_GATES.md](improvement/QUALITY_GATES.md) — validation gates and reporting states.
- [AGENT_RETROSPECTIVES.md](improvement/AGENT_RETROSPECTIVES.md) — reusable lessons.
- [IMPROVEMENT_HISTORY.md](improvement/IMPROVEMENT_HISTORY.md) — append-only adopted improvements.

### Reference
- [REPOSITORY_STRUCTURE.md](reference/REPOSITORY_STRUCTURE.md) — verified repository layout, recommended file locations, growth guidance, and autonomous structure-maintenance rules.
- [IMPLEMENTATION_INVENTORY.md](reference/IMPLEMENTATION_INVENTORY.md) — documented implementation and test inventory; confirm details against current source.

### History
- [CHRONOLOGY.md](history/CHRONOLOGY.md) — historical chronology.
- [DECISIONS.md](history/DECISIONS.md) — recorded project decisions.
- [OPEN_WORK.md](history/OPEN_WORK.md) — recorded open work; verify current status against live trackers.
- [PRODUCTION_LOG.md](history/PRODUCTION_LOG.md) — append-only production history.
- [VALIDATION_EVIDENCE.md](history/VALIDATION_EVIDENCE.md) — historical validation evidence; not proof that the current branch passes.

## Maintenance

When an agent document is added, removed, renamed, or moved, update this index and all affected links in the same task. Update root `AGENTS.md` when its entry-point or required-reading instructions change. Update [repository structure](reference/REPOSITORY_STRUCTURE.md) whenever tracked paths or directory organization changes. For ordinary file additions outside agent documentation, update the structure reference; update this index when navigation, categories, or agent-document paths change. Agents should perform these related updates proactively rather than waiting for a separate request. Do not update unrelated documents merely because a file changed.
