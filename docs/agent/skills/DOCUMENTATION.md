# Markdown Editing and Documentation Maintenance

## Purpose
Make safe, focused, reviewable Markdown changes and keep agent documentation synchronized.

## When to Use
Whenever creating, editing, moving, or validating documentation, especially after non-trivial repository changes.

## Availability Detection
Check lilmd using lilmd --help or npx lilmd --help. Inspect the current documentation tree, index, root [AGENTS.md](../../../AGENTS.md), and relevant history.

## How the Agent Uses This Integration
1. Read the target file and relevant section.
2. Use lilmd targeted operations when available and applicable; check installed help for exact syntax.
3. Prefer small section edits over whole-file rewrites; use dry-run where supported.
4. Inspect the complete resulting file, not only the edited section.
5. Apply update triggers in root [AGENTS.md](../../../AGENTS.md) and update only affected records.
6. Synchronize [INDEX.md](../INDEX.md) and [REPOSITORY_STRUCTURE.md](../reference/REPOSITORY_STRUCTURE.md) when paths/navigation change.
7. Append to [PRODUCTION_LOG.md](../history/PRODUCTION_LOG.md) for meaningful completed work; never rewrite prior entries.
8. Add validation evidence only for checks actually run.
9. Verify relative links, paths, tree snapshots, and consistency.

## Tool Discovery
Check local command availability and installed help. Use repository tools to verify paths and live tracker state.

## Permissions and Safety
Do not install packages or change dependencies without authorization. If lilmd is unavailable, use the agent's ordinary file-editing capability or an available local editor for the requested documentation change. Keep edits focused, preserve unrelated content, inspect the complete diff, and validate the result. Do not install tools or change dependencies without authorization. Preserve append-only history and factual uncertainty.

## Evidence and Verification
Run configured Markdown lint/link checks when available. Manual review is not an automated check.

## Failure Handling
If the preferred editor is unavailable, use the safe fallback described above; report any limitation that prevents a reliable edit. Never claim a tool was used when it was not.

## Reporting
List changed documents, reviewed-but-unchanged documents, and checks not run.
