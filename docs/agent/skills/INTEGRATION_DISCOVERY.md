# Integration Discovery

## Purpose
Discover runtime capabilities without relying on user reminders or stale documentation.

## When to Use
At task start and whenever a new requirement may benefit from an external service, connector, MCP tool, local executable, or specialized capability.

## Availability Detection
Inspect the capabilities exposed by the current harness. For IDE/local agents, check available filesystem and workspace access, terminal execution, Git support, and configured MCP servers or extensions; use the harness's documented discovery UI or tool registry. For hosted agents, inspect the exposed tool registry, MCP servers, connected-app catalog, and authentication/permission indicators. Prior documentation and previous sessions do not prove current availability.

## How the Agent Uses This Integration
1. Translate the task into capability needs.
2. Inspect the live catalog for matching capabilities.
3. Open the relevant service skill from [SKILLS.md](SKILLS.md).
4. Read the exact tool description and input schema before calling it.
5. Confirm connection and permissions are sufficient.
6. Re-discover when task needs change; do not carry assumptions across environments or sessions.
7. If no suitable tool exists, state the limitation once and use a safe alternative.

## Tool Discovery
Use the environment's documented discovery mechanism. Search by capability and service, then inspect candidate schemas. For local tools, verify executable availability and inspect `--help` or official local documentation before use. Distinguish local filesystem/terminal/Git capabilities from remote connectors: one does not imply the other. Never guess names, arguments, selectors, identifiers, or side effects.

## Permissions and Safety
Prefer read-only inspection when sufficient. Ask before destructive actions, publishing, external messages, permission changes, pushes, merges, releases, or transmitting confidential data. Follow root AGENTS.md.

## Evidence and Verification
A tool listing proves discoverability, not successful authentication or operation.

## Failure Handling
Distinguish missing integration, missing authentication, insufficient permission, tool error, and inconclusive result.

## Reporting
Mention only limitations that materially affected the task.
