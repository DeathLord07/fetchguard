# Engineering Quality Gates

Use gates proportionate to the change. Derive exact commands from project configuration and CI; do not assume commands exist.

## Universal Gates
- Review scope and affected files before editing.
- Inspect the complete diff before completion.
- Add deterministic tests for changed behavior and failure paths.
- Check security, privacy, error handling, and compatibility.
- Verify documentation, links, and structure when affected.
- Record exact commands and observed outcomes; never infer a pass.

## Python Code Gates
When configured and relevant, run focused unit tests, integration tests, full suite when feasible, lint, formatting, type checks, packaging/build, and security checks. Review dependencies. Exercise malformed input, boundaries, failures, and resource limits.

## FetchGuard Security Gates
Treat files, URLs, headers, manifests, signatures, and archive metadata as untrusted. Preserve UNKNOWN/inconclusive outcomes. Keep TLS verification enabled. Avoid unbounded reads/downloads/timeouts/resources. Do not silently overwrite destinations. Do not execute, install, open, or automatically extract downloaded content. Redact secrets and sensitive URL components. Separate integrity from authenticity; never claim a file is safe.

## Integration and CI Gates
Verify repository, branch, commit, environment, and project. Missing integrations, failed queries, queued runs, and inaccessible logs are unavailable/inconclusive, not passes. Do not trigger deployments or production mutations without approval.

## Documentation Gates
Keep AGENTS.md authoritative and skills subordinate. Update indexes and structure references when triggered. Preserve append-only history. Distinguish facts, hypotheses, proposals, and validated results.

## Final Gate Report
For each relevant check report Passed, Failed, Not run, Unavailable, or Inconclusive. Include exact commands and limitations. Manual review is not an automated check.
