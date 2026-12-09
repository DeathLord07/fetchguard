# FetchGuard Open Work

## Status Policy
GitHub Issues and pull requests are the source of truth for current status. This file records durable pointers and confirmed work areas; check the live tracker before planning or claiming completion.

## Confirmed Security and Reliability Remediation
A static source review of development commit `6196acafeaee540e492c197904b32b2a53a92cad` identified the following actionable defects. The issues contain reproduction context, required behavior, and acceptance criteria:

| Issue | Area | Focus |
|---|---|---|
| [#17](https://github.com/DeathLord07/fetchguard/issues/17) | Download staging | Stage downloads and atomically finalize only after required verification |
| [#18](https://github.com/DeathLord07/fetchguard/issues/18) | Failure handling | Prevent uninitialized cleanup state from masking the original error |
| [#19](https://github.com/DeathLord07/fetchguard/issues/19) | URL privacy | Redact URL user-info and sensitive query data from all output |
| [#20](https://github.com/DeathLord07/fetchguard/issues/20) | Transport security | HTTPS default, explicit HTTP opt-in, and redirect downgrade protection |
| [#21](https://github.com/DeathLord07/fetchguard/issues/21) | Timeouts | Honor configured connect/read timeout behavior |
| [#22](https://github.com/DeathLord07/fetchguard/issues/22) | Resource bounds | Avoid whole-file memory loading during signature verification without silently changing signature semantics |
| [#23](https://github.com/DeathLord07/fetchguard/issues/23) | Integrity reporting | Ensure missing checksum evidence remains UNKNOWN/non-successful |
| [#24](https://github.com/DeathLord07/fetchguard/issues/24) | Coordination | Ordered remediation tracker and coding-agent execution contract |

The issue descriptions are authoritative for acceptance criteria. The static review is not a substitute for regression tests or runtime validation.

## Other Review Areas
These remain prompts for separate source-and-test verification, not newly confirmed defects:
- Format signature table correctness and advertised catalog coverage.
- Runtime dependency declarations versus actual imports.
- CI triggers, Python-version matrix, and release workflow quality gates.
- Changelog, release metadata, and public compatibility policy.
- CLI result aggregation for all combinations of PASS, FAIL, and UNKNOWN findings.

Create or update a separate issue only after confirming the behavior in the current source and tests and checking for duplicates.

## Agent Execution and Completion
Use [the GitHub workflow](../workflows/GITHUB_WORKFLOW.md) for issue-driven execution. Work one issue at a time on a task-specific branch. Do not commit or push to `main` or `development`; do not merge or promote branches without explicit maintainer authorization.

A task is complete only when:
1. The implementation or documentation change is present.
2. Regression tests cover normal and failure paths.
3. Relevant formatting, lint, type, test, and packaging checks have been run where applicable.
4. Exact commands and observed results are recorded; unrun checks remain unverified.
5. Related user-facing and agent documentation is consistent.
6. The linked issue is updated with implementation and validation evidence.

## Historical Roadmap
Older versions of this file contained repeated milestone lists and conflicting status statements. Those statements are not carried forward as current status. Consult live GitHub and Linear records for roadmap history and current state.
