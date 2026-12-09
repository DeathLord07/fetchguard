# FetchGuard GitHub Workflow Reference

For file and directory placement—including when a new top-level directory is justified—follow the [repository structure and file placement policy](../reference/REPOSITORY_STRUCTURE.md). When a change alters agent-document paths or repository layout, agents are expected to synchronize the structure reference, [agent index](../INDEX.md), and affected links in the same task.

## Branch Safety
- Do not commit or push directly to `main`.
- Use a task-specific branch based on the intended base branch.
- Review the full diff and run relevant checks before proposing a change.
- Push and open a pull request only when requested or required by the agreed workflow.

## Source of Truth
The files under `.github/workflows/` define the actual GitHub Actions workflows. Inspect those files before documenting triggers, permissions, jobs, matrix versions, release behavior, or required checks. This document does not assert that a particular workflow is enabled or currently passing.

Check live GitHub Actions runs for current status. A workflow file existing in the repository does not prove that its latest run succeeded.

## Issues and Pull Requests
- Use GitHub Issues to record and discuss repository work.
- Link pull requests to the issues they address when applicable.
- Review changed files, checks, and discussion before merging.
- Do not copy stale issue counts or milestone states into this reference.

## Templates
Issue templates are maintained under `.github/ISSUE_TEMPLATE/`. Inspect the current directory for the available templates.

## GitHub Projects and Linear
If GitHub Projects or Linear are used for tracking, consult their live records for current status. Do not maintain static issue-to-column or milestone mappings here unless an actively maintained automation defines that mapping.

## Updating This Document
Update this reference only when the repository's actual GitHub workflow changes. Verify every documented workflow detail against the relevant YAML file or live GitHub configuration.
