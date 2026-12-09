# FetchGuard Agent Skills

## Integrations

### Linear (Active)
- List issues, get issue, list milestones, get milestone
- List states, list labels, list projects
- Update issue, create issue, remove label
- Pitfalls: labelIds replaces entire set, empty array clears all

### 5. lilmd - Markdown as a Database for Agents

This skill provides the agent with the lilmd tool for efficient management of large markdown files. lilmd allows the agent to:

- Read specific sections of large markdown files without loading the entire file
- Navigate using hierarchical selectors (e.g., "Section > Subsection")
- Extract specific content using pattern matching
- Write and append to specific sections without overwriting the entire file
- Maintain state across calls using the session_id parameter

### How to Use lilmd
### 5. Read the AGENTS.md file for agent instructions

### 6. Review the Linear issues for the current status

### 7. Read the GitHub Issues for open tasks

### 8. Read the GitHub Actions workflows for CI/CD

### 8. Read the CodeQL configuration for code scanning

### 9. Read the Linear Production Hub project for milestone tracking

### 9. lilmd - Markdown as a Database for Agents

- **lilmd** allows the agent to efficiently read, write, and navigate large markdown files
- **Installation**: `npm i -g lilmd` or `lilmd file.md` without installation
- **Features**:
  - Fast navigation using hierarchical selectors
  - Complex section selectors (e.g., `Section > Subsection`)
  - Link extraction from markdown files
  - Can write, append, and remove entire sections
  - **Must use `npx lilmd` or `node node_modules/.bin/lilmd` when not globally installed**
- **Primary use cases**:
  - Managing large markdown files (AGENTS.md, SKILLS.md, OPEN_WORK.md)
  - Targeted updates without rewriting entire files
  - Maintaining a knowledge base that accumulates over time
  - Efficient reading of specific sections without loading the entire file

### 9. When to Use lilmd

- When SKILLS.md or AGENTS.md grows beyond 200 lines
- When you need to make targeted updates without rewriting the entire file
- When maintaining a knowledge base that accumulates over time
- When you want to efficiently read specific sections without loading the entire file

### 9. When to Use lilmd

- When SKILLS.md or AGENTS.md grows beyond 200 lines
- When you need to make targeted updates without rewriting the entire file
- When you want to maintain a knowledge base that accumulates over time
- When you want to efficiently read specific sections without loading the entire file
EOF\n"

#### Installation
```bash
npm i -g lilmd
# or use without installing:
# lilmd file.md
# or: lilmd file.md
```

#### Key Commands

**Read a section:**
```
lilmd file.md "# Section Title"
```
or
```
lilmd file.md "Section > Subsection"
```

**Write to a section:**
```bash
lilmd file.md --write "Section Title" "New content here"
```

**List all headings:**
```
lilmd file.md
```
Shows file overview and table of contents with heading levels.

### When to Use lilmd

- **Large file management**: When SKILLS.md or other documentation files grow beyond 1000 lines
- **Targeted updates**: When you need to modify specific sections without rewriting the entire file
- **Knowledge base management**: When the agent needs to maintain a knowledge base that grows over time
- **Quick reading**: When you need to quickly check specific sections without loading the entire file

### Example Use Cases

1. **Update AGENTS.md after this session**:
   ```bash
   lilmd AGENTS.md "Production Guidelines" "Added 11 new production guidelines and updated AGENTS.md references"
   
2. **Read AGENTS.md section**:
   ```
   lilmd AGENTS.md "Production Guidelines"
   ```
3. **List all headings in AGENTS.md**:
   ```
   lilmd AGENTS.md
   ```
   Shows the table of contents with heading levels and line numbers.

### When to Use This Skill

- When SKILLS.md or AGENTS.md grows beyond 200 lines
- When you need to make targeted updates without rewriting the entire file
- When you want to maintain a knowledge base that accumulates over time
- When you want to efficiently read specific sections without loading the entire file

### Integration with AGENTS.md

The AGENTS.md file now references SKILLS.md, and lilmd can be used to:
- Read specific sections of AGENTS.md without loading the entire file
- Update specific sections of AGENTS.md without rewriting the entire file
- Maintain a changelog or history of AGENTS.md changes

### When to Use This Skill

- When AGENTS.md or SKILLS.md grows beyond 200 lines
- When you need to make targeted updates without rewriting the entire file
- When you want to maintain a knowledge base that accumulates over time
- When you want to efficiently read specific sections without loading the entire file
EOF\n", ""]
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


## 5. Read the AGENTS.md file for agent instructions

### 6. Review the Linear issues for the current status

### 7. Read the GitHub Issues for open tasks

### 8. Review the GitHub Actions workflows for CI/CD

### 9. Read the CodeQL configuration for code scanning

### 10. Review the Linear Production Hub project for milestone tracking

### Documentation

- **Read the CONTEXT.md file** before starting any work to understand the project's current state and decisions.
- **Review the plan.md** for the project roadmap and milestones
- **Follow the STANDARD.md file** for production standards
- **Read the AGENTS.md file** for agent instructions
- **Review the Linear issues** for the current status
- **Read the GitHub Issues** for open tasks
- **Read the GitHub PRs** for pending changes
- **Read the GitHub Actions workflows** for CI/CD
- **Read the CodeQL configuration** for code scanning
- **Read the Linear Production Hub project** for milestone tracking

### 10. Read the Linear Production Hub project for milestone tracking

### Documentation

- **Update CONTEXT.md** if the project state changes
- **Update the Linear issues** with progress
- **Update the GitHub Issues** as work is completed

## 8. Production Guidelines

1. **Always update or create issues(s) on Linear and GitHub before starting the work,and after completeing that work, use them to keep record of work like a professional developer do. -- Found a bug or starting work on new feature -> create issue on Github -> work -> update the issue -> repeat.
2. If some files get too big, create new files to keep track and name them properly so, agent can understand what they contain.
3. Keep all instruction files in centeralized folder.
4. The README.md file only contain details about the project like what what project is, what it do, what its features are, etc. Not what is the work is going on in production, and it must not contain information that belongs to Issues on GitHub and Linear.
5. Agent must always follow production standards defined in STANDARDS.md during.
6. Prority must be given to bugs, performance, and overall stablity of the project instead of appling new features.
7. With new features, new test must be created to test the stabilty of features.
8. If agent commanded to some part in some file, agent should look files which also contain that same information and also update them. For example, repo structure is present in README.md, and AGENTS.md - if they differ, sync the older entry with newer one.
9. Production Logs must newer be deleted. Production Logs only be update with newer information. If production log files get too big, create new one to record new production logs and write entry at the end of old log file that new logs are entered in different file and write the name of the new log file so, the agent don't update that old log file.
10. Logs must contain a timestamp for every entry. Logs should contain errors found in project during development. No unnecessary errors should be in logs, only important error for future referrence.
11. Agent must never make any commit/push directly to 'main' branch. Working branch is 'development'.\n\n## 9. Quick Reference\n",
- **Update the GitHub PRs** as work is completed
- **Update the GitHub Actions workflows** if workflows are changed
- **Update the CodeQL configuration** if code scanning changes
- **Update the Linear Production Hub project** as progress is made
- **Update the PRODUCTION_LOG.md** with new entries
- **Update the CHRONOLOGY.md** with new sessions
- **Update the DECISIONS.md** with new decisions
- **Update the IMPLEMENTATION_INVENTORY.md** with new implementations
- **Update the VALIDATION_EVIDENCE.md** with new validation results
- **Update the OPEN_WORK.md** with new incomplete tasks
- **Update the PRODUCTION_STANDARD.md** if standards change
- **Update the REPOSITORY_STRUCTURE.md** if structure changes
- **Update the GITHUB_WORKFLOW.md** if workflows change
- **Update the AGENTS.md** if agent instructions change
EOF\n", ""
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

### 8. Data Structure Reference

### 8.1 Data Structure Reference

### 8.1 Data Structure Reference

### 8. Data Structure Reference

### 8.1 Data Structure Reference
- **Data Structure Reference**:
- **Data Structure Reference**:

### 8.1 Data Structure Reference
- **Data Structure Reference**:
- **Data Structure Reference**:

### 8.8 Data Structure Reference
- **Data Structure Reference**:
- **Data Structure Reference**:
- **Data Structure Reference**:

### 9. Quick Reference

### 8.10 Data Structure Reference

### 10. Data Structure Reference

### 10. Data Structure Reference

### 10.10 Data Structure Reference

### 10.10.10 Data Structure Reference

EOF
"
"
"
" 

### 7. Challenging Problems & Solutions (Continued)

### 8. Stack Exchange Integration (Composio-Enabled)

### Integration Status
- **Status**: Integrated through Composio platform
- **Active Connection**: Yes
- **Primary Use**: Community-sourced knowledge, format detection research, security research
EOF\n", ""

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