# FetchGuard Validation Evidence

## Evidence Policy
This file records validation only when a command was actually run and its result was observed. Historical statements do not establish that the current branch passes.

For each new validation entry, record:
- Date and time (including timezone where practical).
- Commit or branch tested.
- Environment and Python version.
- Exact commands executed.
- Pass/fail result and relevant output.
- Any checks not run and the reason.

## Current Branch
No fresh test, lint, type-check, build, or CI run is asserted by this document. Run the applicable checks on the current branch before reporting validation success.

## Static Source Review — 2026-12-09
- **Target:** `development` at `6196acafeaee540e492c197904b32b2a53a92cad`.
- **Method:** Read-only inspection of repository source and workflow files through GitHub.
- **Observed:** Downloader writes directly to the requested output path before optional digest verification; failure handlers can reference `final_path` before assignment; configured connect/read timeouts are not passed through; URL metadata retains the raw URL while the sanitizer does not redact URL user-info; no explicit HTTPS-default or HTTPS-to-HTTP redirect downgrade policy is present in the inspected downloader; Ed25519 file verification reads the entire file into memory; missing checksum entries are represented as UNKNOWN and require aggregation/exit-code regression coverage.
- **Tracked follow-up:** GitHub Issues [#17–#23](https://github.com/DeathLord07/fetchguard/issues/17) and coordination issue [#24](https://github.com/DeathLord07/fetchguard/issues/24).
- **Commands run:** None. This was a static source review only.
- **Tests, lint, type checking, build, and runtime behavior:** Not run and therefore unverified.
- **Limitations:** Findings are scoped to the inspected commit and files. Re-check the latest branch source before implementation or release decisions.

## Historical Claims
Earlier versions of this file contained repeated summaries claiming specific command, module, test, CI, CodeQL, and exit-code verification. Those summaries were duplicated and included repository-history statements that conflict with other records. They are not treated as current evidence here.

Consult GitHub Actions run history and Git commits for historical validation. Confirm the exact commit and workflow run before citing a result.

## Known Product Limitations
These are product-level distinctions, not validation failures:
- Format recognition does not establish file safety.
- A matching hash does not establish authenticity.
- Format detection does not prove complete structural validity.
- Network-dependent features cannot be assumed to work offline.

## New Validation Entry Template
```text
### YYYY-MM-DD — <branch or commit>
- Environment:
- Commands:
- Results:
- Not run:
- Evidence:
```


## Static Source Review — 2026-12-10
- **Target:** `md-fixs` at `a22c88e8fefe69154aeba4aeab685acf47b8f5a5`.
- **Method:** Read-only GitHub API inspection of the pinned branch head and relevant source, tests, and agent documentation.
- **Confirmed in current source:** checksum-manifest UNKNOWN findings were aggregated as CHECKS_PASSED; the CLI returned success for that requested-but-unmatched manifest; wildcard matching used an unanchored regular-expression match; download metadata retained raw URL user-info/query values in `final_url`; the downloader writes directly to the requested destination and does not use its connect/read timeout arguments.
- **Changes prepared on a separate task branch:** anchor wildcard matching, preserve UNKNOWN for requested manifest checks, assign exit code 4 to requested-but-inconclusive manifest verification, and redact URL user-info plus credential-like query parameters in reported URL metadata.
- **Commands run:** None. Repository source was inspected remotely; no local checkout or Python test execution was available in this step.
- **Tests, lint, type checking, build, and runtime behavior:** Not run and therefore unverified.
- **Remaining high-priority work:** atomic download staging/finalization, destination symlink/path handling, phase-aware timeouts, HTTPS redirect downgrade prevention, signature input bounds, and test/recognition coverage.


## Remediation Update — 2026-12-10
- **Branch:** `security/remediation-md-fixs`
- **Changes:** Added fail-closed checksum-manifest aggregation and exit code 4; anchored wildcard matching; redacted URL user-info and credential-like query parameters; replaced direct destination writes with same-directory staging, optional digest verification before atomic replacement, cleanup, HTTPS-only URL validation, and HTTPS downgrade redirect rejection.
- **Timeout limitation:** Python's current urllib transport uses a single socket timeout. The downloader applies the stricter configured connect/read value, but independent phase-specific timeouts and a total wall-clock deadline are not implemented. This is explicitly not considered resolved.
- **Validation:** Changes were written through GitHub Git-data APIs. No local interpreter or test runner was available; tests, lint, type checks, package build, and runtime behavior remain unverified.
