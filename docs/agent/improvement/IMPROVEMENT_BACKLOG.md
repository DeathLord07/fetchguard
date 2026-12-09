# Engineering Improvement Backlog

This backlog contains evidence-backed candidates. Check live GitHub and Linear state before treating tracker references/statuses as current.

## Status Definitions
- **Candidate:** signal recorded, not corroborated.
- **Ready:** evidence and scope sufficient to prioritize.
- **In progress:** implementation/investigation started.
- **Blocked:** waiting on decision, permission, or dependency.
- **Validated:** implemented and relevant checks support the result.
- **Deferred:** postponed with rationale.
- **Rejected:** evidence or project direction does not justify the change.

## Prioritization
Assess user impact, security risk, likelihood, recurrence, confidence, and effort. Security and data-loss risks receive elevated priority. Avoid duplicates and stale tracker snapshots.

## Current Candidates
No candidates have been independently re-validated and accepted while establishing this system. Historical audit notes and old tracker snapshots are not current findings until rechecked.

## Entry Template
~~~markdown
### [Short problem statement]
- **Status:** Candidate
- **Priority:** High / Medium / Low
- **Area:** module, workflow, documentation, CI, or integration
- **Evidence:** exact test, log, issue, telemetry event, source location, or reproducible observation
- **Impact:** user, security, reliability, or maintenance consequence
- **Confidence:** High / Medium / Low, with reason
- **Proposed next step:** smallest useful investigation or change
- **Owner / tracker:** only when confirmed
- **Validation required:** evidence needed to close the item
- **Updated:** YYYY-MM-DD
~~~

## Maintenance Rules
Record evidence, not vague wishes. Separate observations from hypotheses. Recheck tracker state. Close candidates with documented reasons. Do not add items merely to make the backlog look active.
