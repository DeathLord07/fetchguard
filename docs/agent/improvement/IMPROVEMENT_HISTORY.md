# Engineering Improvement History

Append-only record of improvements adopted into FetchGuard's engineering process. Do not rewrite or delete prior entries.

## Entries

### 2026-12-09 — Modular agent skills and evidence-driven improvement process
- **Change:** Added automatic integration discovery and just-in-time skill loading; split integration/workflow instructions into focused skill files; established backlog, quality gates, retrospective format, and append-only improvement history.
- **Reason:** Reduce repeated reminders, improve tool-use consistency, and turn verified lessons into controlled process improvements.
- **Evidence:** Existing agent instructions and skills reviewed on branch md-fixs. Runtime integration availability is not asserted.
- **Validation:** Documentation and Git tree changes reviewed. Automated Markdown lint, link checker, and application tests were not run.
- **Limitations:** This documentation does not configure background automation, guarantee integrations are connected, or permit unrestricted self-modification.
### [Unknown format extension mismatch becomes pass instead of unknown]
- **Status:** Validated
- **Priority:** High
- **Area:** filetypes, CLI
- **Evidence:** compare_extension_with_format returned True when format undetected, violating "An unknown or unsupported check remains unknown rather than becoming a pass"
- **Impact:** Files with undetectable formats were incorrectly reported as having matching extensions instead of unknown
- **Confidence:** High - direct code inspection and test verification
- **Proposed next step:** Change compare_extension_with_format to return None instead of True when format is undetected; update do_inspect to handle None
- **Owner:** autonomous agent
- **Validation required:** Tests pass with the fix
- **Updated:** 2026-12-09

