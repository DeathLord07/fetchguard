# FetchGuard GitHub Workflow Reference

For file and directory placement—including when a new top-level directory is justified—follow the [repository structure and file placement policy](../reference/REPOSITORY_STRUCTURE.md). When a change alters agent-document paths or repository layout, agents are expected to synchronize the structure reference, [agent index](../INDEX.md), and affected links in the same task.

## Branch Safety and Authorization
- Never work directly on `main` or `development`; create a task-specific branch from the latest intended base-branch commit.
- Fetch the current branch head and current file contents before making repository changes. Do not rely on remembered SHAs or stale file copies.
- Do not commit or push any branch unless the user explicitly authorizes that operation. A request to edit files does not by itself authorize a commit or push.
- Do not create a pull request, merge, close issues, change issue content, or promote branches unless the user explicitly authorizes that specific operation.
- The maintainer alone controls promotion from `development` to `main`.
- Review the full diff and run relevant checks before proposing a change.

## Local and Hosted GitHub Access
- Discover the current harness capabilities before choosing a workflow; do not assume that a hosted connector is available to a local IDE agent.
- When an authenticated GitHub integration is exposed, read its tool descriptions and schemas and verify permissions before use.
- When no GitHub connector is exposed, use local Git for branch and diff operations. Use the GitHub CLI (`gh`) for remote issues, pull requests, and Actions only when it is installed and authenticated; verify with `gh auth status` and inspect command help before mutations.
- If `gh` is unavailable or unauthenticated, continue with safe local work where possible and report which remote operations cannot be performed. Never claim a remote mutation succeeded without verifying it.
- Do not transmit private repository contents to third-party services or models without authorization.

## Source of Truth
The files under `.github/workflows/` define the actual GitHub Actions workflows. Inspect those files before documenting triggers, permissions, jobs, matrix versions, release behavior, or required checks. This document does not assert that a particular workflow is enabled or currently passing.

Check live GitHub Actions runs for current status. A workflow file existing in the repository does not prove that its latest run succeeded. A missing or skipped run is not a pass.

## Issues as Agent Work Contracts
- Search open and closed issues for duplicates before creating a new issue.
- Write issues with a concise problem statement, observed evidence, impact, required behavior, and testable acceptance criteria.
- Separate verified observations from hypotheses and follow-up investigation.
- For security or reliability work, specify failure behavior, cleanup, resource limits, and observable CLI/JSON/exit-code behavior where relevant.
- Keep an umbrella tracking issue for sequencing and dependencies; keep implementation acceptance criteria in focused child issues.
- Agents should work one issue at a time. Start from the latest `development` commit on a dedicated task branch unless the maintainer explicitly selects another base.
- Reproduce the defect before changing code. Add regression tests for the reported failure and adjacent boundary cases.
- Keep the implementation focused; do not bundle unrelated refactors or silently change public behavior.
- Update the linked issue with the branch/PR, test commands, results, and remaining limitations.
- Close an issue only after its acceptance criteria are met and the implementation is merged through the maintainer-approved workflow.

## Pull Requests and Review
- Link each implementation pull request to its issue using GitHub's closing keywords only when automatic closure on merge is intended; otherwise use a plain reference.
- Include a concise summary, security/reliability impact, tests run, checks not run, and compatibility implications.
- Review the complete diff, test evidence, CI status, and discussion before merging.
- Do not treat a green lint job as proof of runtime correctness or security.
- Do not merge or retarget work to `main` or `development` without explicit authorization.

## Templates
Issue templates are maintained under `.github/ISSUE_TEMPLATE/`. Inspect the current directory for the available templates. Templates should prompt for reproduction, expected/actual behavior, environment, evidence, and acceptance criteria without forcing irrelevant fields.

## GitHub Projects and Linear
If GitHub Projects or Linear are used for tracking, consult their live records for current status. Do not maintain static issue-to-column or milestone mappings here unless an actively maintained automation defines that mapping.

## Updating This Document
Update this reference only when the repository's actual GitHub workflow changes. Verify every documented workflow detail against the relevant YAML file or live GitHub configuration.
