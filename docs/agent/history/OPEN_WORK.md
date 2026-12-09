# FetchGuard Open Work

## Status Policy
This file does not declare current GitHub issue or Linear milestone status. Those systems are the source of truth and must be checked live before planning work.

## Work Requiring Current Review
- Review open GitHub Issues and pull requests to identify active work.
- Compare proposed work against the current source tree and test suite.
- Verify whether roadmap items are still applicable before treating them as pending.
- Review documented security and reliability gaps against current implementation and tests.
- Update this file only when a task is confirmed as open and has a traceable issue, decision, or owner.

## Technical-Debt Review Areas
These are review prompts, not confirmed defects:
- Download failure handling and cleanup.
- Timeout and maximum-size enforcement.
- URL and credential redaction.
- Handling of missing or mismatched integrity evidence.
- Destination conflict and overwrite behavior.
- Deterministic tests for network and filesystem failure paths.
- Consistency between CLI behavior, JSON reports, and exit codes.

Confirm each item in source and tests before creating or updating an issue.

## Completion Criteria
A task should be marked complete only when:
1. The implementation or documentation change is present.
2. Relevant tests and checks have been run.
3. The observed results are recorded.
4. Related user-facing and agent documentation is consistent.
5. The linked issue or project record is updated when applicable.

## Historical Roadmap
Older versions of this file contained repeated milestone lists and conflicting status statements. Those statements are not carried forward as current status. Consult the live GitHub and Linear records for roadmap history and current state.
