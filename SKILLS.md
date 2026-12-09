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

## Challenging Problems & Solutions

This section documents difficult problems the agent may encounter and their efficient solutions, so the agent doesn't waste tokens/time searching for answers during production work.

### 1. SSL Certificate Verification Failures
**Problem**: HTTPS connection failures when installing packages or making API calls due to certificate verification errors.
- **Symptom**: `SSLCertVerificationError`, `certificate verify failed`, unable to get local issuer certificate
- **Solution**: 
  - Use `--trusted-host pypi.org` flag with pip
  - Set `PIP_CERT` environment variable to custom CA bundle
  - For Python requests: `verify=False` (only for testing, not production)
  - Create a custom CA bundle from system certificates
  - In composeio: Use `COMPOSIO_MANAGE_CONNECTIONS` to re-establish active connections

### 2. Git Large File Conflicts
**Problem**: Merge conflicts with large binary files or generated documentation.
- **Symptom**: `Git large object is not available` or merge conflict markers
- **Solution**:
  - Use `git lfs track` for large files
  - Use `git rerere` to reuse resolution records
  - For documentation: regenerate from source rather than merging generated files
  - Use `.gitattributes` to define file handling (merge=union, renormalize)

### 3. Linear Issue Key Resolution
**Problem**: Unable to find Linear issue UUID or shorthand identifier.
- **Symptom**: `LINEAR_GET_LINEAR_ISSUE` returns error, cannot locate issue
- **Solution**:
  - Use `LINEAR_LIST_LINEAR_ISSUES()` to browse all issues
  - Use issue numbers directly (e.g., `ENG-123`, `MAN8-456`)
  - Check Linear web interface for exact issue keys
  - Use `LINEAR_LIST_LINEAR_PROJECTS` to find project-associated issues

### 4. GitHub Actions Workflow Trigger
**Problem**: Unable to trigger or find the correct workflow to automate.
- **Symptom**: Workflow not triggering, wrong workflow name
- **Solution**:
  - List available workflows: `GITHUB_ACTIONS_LIST_WORKFLOWS()`
  - Check workflow filenames in `.github/workflows/`
  - Use workflow dispatch with `workflow_dispatch` event
  - Verify workflow name matches exactly (case-sensitive)

### 5. Format Detection Edge Cases
**Problem**: File format detection returns `None` for valid files.
- **Symptom**: `detect_format()` returns `(None, None)` for known formats
- **Solution**:
  - Check file magic bytes match expected signatures
  - Ensure file is not truncated or corrupted
  - Verify extension matches format catalog entries
  - Use `compare_extension_with_format()` for extension/format mismatch analysis
  - Check if format is in V1_RECOGNITION_CATALOG but not detectable by filetype library

### 5. Composite Tool Execution Failures
**Problem**: `composio_multi_execute_tool` fails or returns unexpected results.
- **Symptom**: Tool execution errors, timeout errors, invalid arguments
- **Solution**:
  - Verify all toolkit connections are active before execution
  - Ensure tools are logically independent (no output-to-input dependencies)
  - Use `sync_response_to_workbench=true` for large responses
  - Check tool schema compliance before providing arguments
  - Review pitfalls section for each integration in SKILLS.md

### 6. Sentry Event Capture
**Problem**: Errors not appearing in Sentry dashboard.
- **Symptom**: `SENTRY_CAPTURE_EXCEPTION` returns success but no events visible
- **Solution**:
  - Verify Sentry DSN is correctly configured
  - Check event format matches Sentry expectations
  - Ensure exception has proper traceback information
  - Verify project access permissions in Sentry

## Quick Reference: Problem-Solution Pairs

| Problem | Solution | Time to Resolve |
|---------|----------|-----------------|
| SSL verification failure | `--trusted-host` flag or custom CA | 2-5 minutes |
| Linear issue not found | List issues or use issue number | 1-3 minutes |
| Git merge conflict | `git rerere` or `git lfs` | 5-15 minutes |
| GitHub Actions not triggering | List workflows, check name | 2-5 minutes |
| Format detection failure | Check magic bytes, catalog entries | 2-5 minutes |
| Composio tool failure | Verify connections, schema compliance | 3-8 minutes |
| Sentry not capturing | Check DSN, event format | 3-5 minutes |

## Production Workflow Tips

1. **Always check the "Pitfalls" section** in each integration before executing
2. **Use the Quick Reference table** above for fastest problem resolution
3. **Document new problems** in SKILLS.md after resolution for future reference
4. **Use composio_multi_execute_tool** for independent tools to save time
5. **Set session_id** for all workflows to maintain state across calls
6. **Read tool schemas** before providing arguments to prevent execution errors

### 7. Heredoc Complexity in Production Scripts
**Problem**: The heredoc approach is failing because of the complexity and length. Let me use Python to write the file instead, which will be more reliable.
- **Symptom**: Heredoc syntax errors, variable expansion issues, length limitations, quoting nightmares when dealing with complex multi-line content
- **Solution**:
  - Use Python `write()` calls with proper string handling for complex multi-line content
  - Use Python triple-quoted strings (`"""..."""` or `'''...'''`) for fixed content
  - For dynamic content, use f-strings with proper escaping
  - Store complex content in external data files and read them in Python
  - Use Python's `textwrap.dedent()` for dedenting multi-line strings
  - Example pattern:
    ```python
    content = """\
    This is complex multi-line content
    that would be difficult in a heredoc.
    It can include $variables and special characters
    more reliably with Python.
    """
    with open('path/to/file', 'w') as f:
        f.write(content)
    ```

### 8. Large File Write Operations
**Problem**: Performance issues when writing large files or many small files.
- **Symptom**: Slow write operations, memory issues, incomplete writes
- **Solution**:
  - Use streaming writes with `shutil.copyfileobj()`
  - Use chunked writing for very large files
  - Batch file operations and close files properly
  - Consider using `pathlib.Path.write_text()` for simpler cases
  - For very large operations, consider using temporary files and rename

### 6. Sentry Event Capture
**Problem**: Errors not appearing in Sentry dashboard.
- **Symptom**: `SENTRY_CAPTURE_EXCEPTION` returns success but no events visible
- **Solution**:
  - Verify Sentry DSN is correctly configured
  - Check event format matches Sentry expectations
  - Ensure exception has proper traceback information
  - Verify project access permissions in Sentry

## Quick Reference: Problem-Solution Pairs

| Problem | Solution | Time to Resolve |
|---------|----------|-----------------|
| SSL verification failure | `--trusted-host` flag or custom CA | 2-5 minutes |
| Linear issue not found | List issues or use issue number | 1-3 minutes |
| Git merge conflict | `git rerere` or `git lfs` | 5-15 minutes |
| GitHub Actions not triggering | List workflows, check name | 2-5 minutes |
| Format detection failure | Check magic bytes, catalog entries | 2-5 minutes |
| Composio tool failure | Verify connections, schema compliance | 3-8 minutes |
| Sentry not capturing | Check DSN, event format | 3-5 minutes |
| Heredoc complexity | Use Python to write files | 2-5 minutes |
| Large file writes | Use streaming/chunked writes | 2-5 minutes |

## Production Workflow Tips

1. **Always check the "Pitfalls" section** in each integration before executing
2. **Use the Quick Reference table** above for fastest problem resolution
3. **Document new problems** in SKILLS.md after resolution for future reference
4. **Use composio_multi_execute_tool** for independent tools to save time
5. **Set session_id** for all workflows to maintain state across calls
6. **Read tool schemas** before providing arguments to prevent execution errors
This section should be the first place the agent checks when encountering difficult problems, significantly reducing search time and token usage during production work.
This section should be the first place the agent checks when encountering difficult problems, significantly reducing search time and token usage during production work.
```