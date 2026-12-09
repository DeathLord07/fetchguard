# FetchGuard Project Decisions

This file records durable product and engineering principles. It intentionally excludes stale project status and speculative integration plans.

## Product Decisions

### Evidence Before Conclusions
Reports should state what was checked and what evidence was available. Conclusions must not exceed the evidence.

### Unknown Is a Valid Result
Unsupported, missing, or inconclusive evidence must remain unknown. It must not be silently converted into a pass.

### Integrity Is Not Authenticity
A digest match proves that the file matches the supplied digest. It does not prove who created or published the file, or whether the file is trustworthy.

### Detection Is Not Validation
A detected signature or likely format does not prove that the complete file is well-formed, harmless, or safe to open.

### Offline-First Local Operations
Local inspection and hashing should not require network access. Network-dependent functionality must be explicit.

## Download and File-Handling Decisions

### No Silent Overwrite
An existing destination must not be replaced without explicit user authorization.

### No Automatic Execution or Extraction
Downloaded files must not be executed, installed, opened, or automatically extracted.

### Bounded and Verifiable Downloads
Network downloads should be streamed with explicit limits and timeouts, TLS verification enabled, temporary-file handling, cleanup, and required verification before finalization.

### Treat External Metadata as Untrusted
Remote filenames, MIME types, redirects, URLs, and checksum manifests are inputs or claims, not trusted facts.

## Engineering Decisions

### Python Package Layout
The repository currently documents a root-level `fetchguard/` package. Do not describe it as `src/fetchguard/`. Any layout migration requires an explicit code, packaging, test, and documentation change.

### Minimal and Reviewed Dependencies
Prefer a small dependency surface and review dependency changes.

### Reproducible Behavior
CLI results, JSON output, and exit-code semantics should be documented and covered by deterministic tests.

## Documentation Decisions
- `README.md` is the user-facing product guide.
- `STANDARD.md` is the canonical production standard.
- `AGENTS.md` contains contributor and agent workflow instructions.
- `docs/agent/skills/SKILLS.md` is the skill index; focused files under docs/agent/skills document integration and workflow procedures. Runtime availability must be discovered rather than assumed.\n- `AGENTS.md` remains authoritative for automatic integration discovery, skill loading, and bounded continuous improvement.\n- Engineering process improvements must be evidence-driven and must not silently weaken security requirements or approval boundaries.
- `docs/agent/history/` contains project history and evidence records.

## Changing a Decision
When a decision changes, record the new decision, rationale, date, and supporting issue or commit. Do not silently rewrite historical rationale or represent a proposal as an approved decision.
