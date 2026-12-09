# FetchGuard Agent Skills

## Integrations

### Linear (Active)
- List issues, get issue, list milestones, get milestone
- List states, list labels, list projects
- Update issue, create issue, remove label
- Pitfalls: labelIds replaces entire set, empty array clears all
- Always check success flag

### GitHub (Active)
- Create issue, list issues, get issue, close/reopen
- Create PR, list PRs, get PR, comment
- Search issues/PRs, repo status
- Using `gh` CLI for issue/PR/repo operations

### GitHub Actions (Active)
- List workflows, get workflow, trigger workflow, cancel
- Get workflow run, list runs

### Sentry (Active)
- Capture exception, capture message, get event
- List projects, get project

### Git (Active)
- Status, add, commit, push, branch, checkout, log, diff

## Quick Reference

### GitHub CLI (`gh`)
- `gh issue list` - List issues
- `gh issue create ...` - Create issue
- `gh pr list` - List pull requests
- `gh pr create ...` - Create PR
- `gh pr diff <number>` - View PR diff
- `gh repo status` - Repository status
- `gh workflow list` - List workflows

### Linear
- `LINEAR_LIST_LINEAR_ISSUES()` - List issues
- `LINEAR_GET_LINEAR_ISSUE(issue_id)` - Get issue
- `LINEAR_UPDATE_ISSUE(issue_id, state_id, label_ids)` - Update issue

### Git
- `git status` - Check status
- `git add .` - Stage files
- `git commit -m "msg"` - Commit changes
- `git push origin development` - Push to remote
- `git checkout -b branch-name` - Create and switch branch
- `git log --oneline -10` - View commit history
- `git diff` - View changes

## Usage Guidelines

1. **Always verify connections are active** before executing toolkit tools
2. **Use `composio_multi_execute_tool`** for independent tools in parallel
3. **Set `session_id`** for workflows
4. **Read tool schemas** before providing arguments
5. **Review common pitfalls** for each integration (documented in each section)

## Workflow Example

To update a Linear issue when a FetchGuard milestone completes:

```python
# 1. Get the issue
issue = LINEAR_GET_LINEAR_ISSUE(issue_id="MAN8-4")

# 2. Update the state and milestone
LINEAR_UPDATE_ISSUE(
    issue_id="MAN8-4",
    state_id="active_state_uuid",
    milestone_id="milestone_uuid"
)
```

Or using GitHub CLI to create a release tracking issue:

```bash
gh issue create \
  --title "FetchGuard v0.2.0 Release" \
  --body "Release notes and changes" \
  --label "release"
```