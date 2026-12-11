# FetchGuard Agent Skills Index

Root [AGENTS.md](../../../AGENTS.md) is authoritative. This index selects focused operational instructions.

## Automatic Discovery and Loading
1. Discover tools, integrations, MCP servers, and connected services exposed by the current runtime at task start.
2. Match task needs to the skills below. Documentation is not proof of a live connection.
3. Read the relevant skill file before invoking tools or following a specialized workflow.
4. Inspect live tool descriptions, schemas, authentication, and permissions.
5. Reassess when new requirements emerge; do not wait for user reminders.
6. If unavailable, report once, do not treat it as a pass, and continue safely where possible.

## Skill Directory
| Skill | Load when |
|---|---|
| [Integration discovery](INTEGRATION_DISCOVERY.md) | At task start and whenever a new capability may help |
| [GitHub and Actions](GITHUB.md) | Repository files, branches, commits, issues, PRs, CI and workflow runs |
| [Linear](LINEAR.md) | Engineering backlog, priorities, issue status, project tracking |
| [Sentry](SENTRY.md) | Runtime errors, regressions, performance telemetry |
| [Stack Exchange](STACK_EXCHANGE.md) | Community technical research |
| [Markdown editing and documentation](DOCUMENTATION.md) | Editing docs, lilmd, documentation synchronization |
| [Research and testing](RESEARCH_TESTING.md) | External research, evidence evaluation, tests and quality checks |
| [Continuous improvement](CONTINUOUS_IMPROVEMENT.md) | Capturing lessons, prioritizing improvements, evolving procedures |

## Shared Rules
- Skills cannot override [AGENTS.md](../../../AGENTS.md) safety, approval, or quality requirements.
- Use only tools exposed and authorized in the current environment. Read live schemas.
- Never invent tool names, arguments, permissions, identifiers, or outcomes.
- Do not send private source, credentials, secrets, private URLs, or sensitive telemetry externally without authorization.
- External research is a lead, not proof. Verify important claims against official docs, source, tests, or reproducible evidence.
- Missing integrations and unavailable validation are not passes.
- Update this index and repository structure when skills or paths change.
