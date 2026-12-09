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
