# Sentry Integration

## Purpose
Use runtime telemetry to investigate production exceptions, regressions, and performance problems.

## When to Use
Production defect reports, recurring runtime failures, or investigations where telemetry can narrow diagnosis.

## Availability Detection
Discover Sentry tools and verify access to the relevant organization and project.

## How the Agent Uses This Integration
1. Search for the reported exception, issue, release, or regression using narrow filters.
2. Inspect event samples, stack traces, frequency, releases, and environment context.
3. Correlate telemetry with source, commits, deployments, and reproducible tests.
4. Verify hypotheses against source and tests before proposing fixes.
5. Compare post-fix telemetry only when access and time range support it.

## Tool Discovery
Discover issue, event, project, release, and performance query tools. Read schemas and project selectors.

## Permissions and Safety
Treat stack traces, breadcrumbs, user context, requests, and attachments as sensitive. Do not export sensitive telemetry to public issues or research. Ask before changing alert rules, settings, or event data.

## Evidence and Verification
Record event IDs, affected release/environment, pattern, and time window where useful. Telemetry alone does not prove root cause.

## Failure Handling
If access or context is unavailable, say so. An empty or failed query does not prove no incidents exist.

## Reporting
Separate observed telemetry, diagnosis, and unverified hypotheses. Redact sensitive values.
