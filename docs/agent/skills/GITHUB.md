# GitHub and GitHub Actions

## Purpose
Use GitHub for repository state, branches, commits, issues, PRs, reviews, files, workflows, and CI evidence.

## When to Use
Repository inspection or changes, tracked work, code review, CI diagnosis, and validation.

## Availability Detection
Discover GitHub tools and verify access to the target repository. A URL or this document alone does not prove access.

## How the Agent Uses This Integration
1. Confirm repository, active branch, intended base, and current branch head.
2. Fetch current file contents before editing.
3. Check related issues and PRs; use live tracker state.
4. Inspect exact tool schemas and permissions before operations.
5. Read actual workflow YAML before describing triggers, jobs, or permissions.
6. Correlate workflow runs and logs with the exact commit under review.
7. Review the complete diff and compare with base.
8. Do not push, create a PR, merge, deploy, release, or publish unless explicitly requested.

## Tool Discovery
Find repository metadata, file fetch, branch/ref, issue, PR, commit, tree, compare, workflow, run, job/log, artifact, and status tools. Read exact schemas and use confirmed identifiers.

## Permissions and Safety
Never commit secrets. Do not force-push or rewrite history without explicit authorization. Confirm expected branch SHA before updating a ref. Do not expose secrets from CI logs or trigger deployment workflows without approval.

## Evidence and Verification
Use live responses for branch heads, issue/PR state, commit SHAs, diffs, and workflow results. Queued runs are not passes; API acceptance is not proof of successful CI.

## Failure Handling
If access is missing or a write fails, stop before retrying with broader permissions. Re-fetch branch state after concurrency conflicts. Inaccessible logs or incomplete runs are inconclusive.

## Reporting
Report branch, commit, files changed, comparison, exact CI commit and outcome, and whether a commit/push/PR was created.
