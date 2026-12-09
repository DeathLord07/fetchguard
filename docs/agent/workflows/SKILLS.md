# FetchGuard Agent Skills

This file records available agent workflows and tool-use guidance. Availability of an integration depends on the current execution environment and authenticated connections; do not assume a tool is connected merely because it is listed here.

For file locations, new directories, and the agent's responsibility to synchronize repository documentation without repeated prompting, follow the [repository structure and file placement policy](../reference/REPOSITORY_STRUCTURE.md).

## Markdown Editing: lilmd

Use `lilmd` for targeted navigation and edits to Markdown documents when the executable is available.

### Availability and installation
- Check availability with `lilmd --help` or `npx lilmd --help`.
- Do not install packages or modify project dependencies without authorization.
- If the command is unavailable, do not claim to have used it. Ask for authorization before using an alternate Markdown editing method.

### Common operations
```bash
lilmd file.md
lilmd read file.md "# Section"
lilmd grep file.md "pattern"
lilmd set file.md "Section" < replacement.md
lilmd append file.md "Section" < addition.md
lilmd insert file.md --after "Section" < addition.md
```

Check the installed version's help before relying on command options. Use dry-run functionality where supported and inspect the result after every structural edit. Prefer targeted section operations over rewriting large documents.

Use lilmd especially for large files such as `AGENTS.md` and history documents. It is an editing aid, not a substitute for reviewing the complete resulting document.

## Repository Workflow

Before work:
1. Read root `AGENTS.md`, [project context](../getting-started/CONTEXT.md), and [production standards](../standards/STANDARD.md).
2. For file creation or movement, read the [repository structure and placement policy](../reference/REPOSITORY_STRUCTURE.md).
3. Inspect the relevant source files and tests.
4. Check the active branch and relevant GitHub issues or pull requests.
5. Confirm that required integrations are actually available.

After work:
1. Run relevant tests and checks.
2. Review the complete diff.
3. Perform the mandatory documentation impact review in root `AGENTS.md`; update every triggered document in the same task.
4. Keep `CONTEXT.md` synchronized with stable product and repository facts, and `SKILLS.md` synchronized with actual tools, integrations, and repeatable workflows. Do not leave these updates for a later cleanup pass.
5. Update `REPOSITORY_STRUCTURE.md`, `IMPLEMENTATION_INVENTORY.md`, and `INDEX.md` when their respective path, inventory, or navigation triggers occur.
6. Append a dated `PRODUCTION_LOG.md` entry for every meaningful completed task. Never rewrite or delete existing production-log entries.
7. Update `DECISIONS.md`, `OPEN_WORK.md`, and `CHRONOLOGY.md` only when their documented triggers apply and evidence supports the update.
8. Add validation to `VALIDATION_EVIDENCE.md` only for commands actually executed and results actually observed; include what was not run.
9. Verify changed links, path references, and any documented tree; report files updated, files reviewed but unchanged, and validation not performed.

## Integrations

The project documentation has previously referenced Linear, GitHub, GitHub Actions, Sentry, and Git. Use only integrations exposed and authenticated in the current environment. Read the tool schema before invoking an integration. Never invent tool names, arguments, identifiers, or successful outcomes.

### GitHub
Use GitHub for repository files, issues, pull requests, branches, and workflow information when the corresponding authenticated tools are available. Do not push directly to `main`.

### Linear
Use Linear for project and issue tracking only when the connection is available. Confirm issue identifiers and current states from live results rather than copying old status statements from documentation.

### GitHub Actions
Inspect the actual workflow files and recent run results before describing CI behavior or status. Workflow documentation can become stale.

### Sentry
Use Sentry only when the project connection and relevant project access are available. Avoid transmitting secrets or unnecessary sensitive data.

## Security and Evidence Principles

- Treat all external input as untrusted.
- Keep TLS verification enabled.
- Do not upload files, hashes, or private URLs to third parties by default.
- Do not convert an unavailable check into a successful check.
- Distinguish integrity evidence from authenticity and safety.
- Record validation results only when the commands were actually run and their output was observed.
