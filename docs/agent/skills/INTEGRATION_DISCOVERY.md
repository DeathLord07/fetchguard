# Integration Discovery

## Purpose
Discover runtime capabilities without relying on user reminders or stale documentation.

## When to Use
At task start and whenever a new requirement may benefit from an external service, connector, MCP tool, local executable, or specialized capability.

## Availability Detection
Inspect the current runtime's tool registry, MCP server list, connected-app catalog, and authentication/permission indicators where exposed. Prior documentation and previous sessions do not prove current availability.

## How the Agent Uses This Integration
1. Translate the task into capability needs.
2. Inspect the live catalog for matching capabilities.
3. Open the relevant service skill from SKILLS.md.
4. Read the exact tool description and input schema before calling it.
5. Confirm connection and permissions are sufficient.
6. Re-discover when task needs change; do not carry assumptions across environments or sessions.
7. If no suitable tool exists, state the limitation once and use a safe alternative.

## Tool Discovery
Use the environment's documented discovery mechanism. Search by capability and service, then inspect candidate schemas. Never guess names, arguments, selectors, identifiers, or side effects.

## Permissions and Safety
Prefer read-only inspection when sufficient. Ask before destructive actions, publishing, external messages, permission changes, pushes, merges, releases, or transmitting confidential data. Follow root AGENTS.md.

## Evidence and Verification
A tool listing proves discoverability, not successful authentication or operation.

## Failure Handling
Distinguish missing integration, missing authentication, insufficient permission, tool error, and inconclusive result.

## Reporting
Mention only limitations that materially affected the task.
