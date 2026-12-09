# Research, Testing, and Validation

## Purpose
Establish reliable technical facts and validate changes with reproducible evidence.

## When to Use
Unfamiliar APIs, library behavior, security questions, architecture options, compatibility, code changes, bug fixes, dependency work, and release checks.

## Availability Detection
Discover approved search/documentation tools and inspect project configuration, CI workflows, test tools, and local executables.

## How the Agent Uses This Integration
1. Define the question or changed behavior and what evidence resolves it.
2. Prefer official specifications, vendor docs, maintained project docs, and source code; use community sources as leads.
3. Check version context and applicability to project dependencies.
4. Inspect existing tests and commands in project config and CI.
5. Run focused tests first, then broader relevant checks; include negative, boundary, and failure paths.
6. Keep tests deterministic and mock external services unless explicitly testing an authorized integration.
7. Run configured lint, type, packaging, build, and security checks when relevant.
8. Review actual output and exit status; record exact commands and outcomes.
9. Distinguish observed fact, authoritative source, community suggestion, hypothesis, and test result.

## Tool Discovery
Discover search tools by capability. Discover test runners and quality tools from pyproject.toml, lock/config files, scripts, and CI. Read tool schemas; do not invent commands or install tools without authorization.

## Permissions and Safety
Do not send private source, secrets, private URLs, user data, or sensitive telemetry to external search services. Do not execute downloaded artifacts or untrusted files. Avoid tests that contact real services or mutate production data without approval.

## Evidence and Verification
A focused test does not prove the full suite passes. Distinguish Passed, Failed, Skipped, Unavailable, Not run, and Inconclusive. Cite material external claims.

## Failure Handling
A command unavailable or failing to start is distinct from a test failure. Conflicting or insufficient evidence remains uncertain.

## Reporting
List exact checks, results, limitations, and important checks not run.
