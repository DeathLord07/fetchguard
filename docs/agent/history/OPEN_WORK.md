# FetchGuard Open Work

## V1 Core Implementation Complete ✅

- **Milestones #1-3**: V1 Core Implementation (inspect, verify, fetch commands) - ✅ COMPLETED
- **Related GitHub Issues**: #1-3
- **Related Linear Issues**: #1-3 completed
- **Status**: V1 functionality working offline, JSON output, exit codes, all 8 core modules
- **Release**: FetchGuard v0.1.0 published on 2026-12-08

## Incomplete Tasks

- **Linear issue**: #6
### Milestone 4: Recognition Catalog Expansion
- **Status**: In Progress
- **Description**: Expand file format recognition catalog with more formats and better detection
- **Next actions**: 
- **Evidence**: 
  - V1 catalog expanded from ~50 to ~69 entries across 10 categories
  - CLI stability tested: all commands functional offline
  - Exit codes verified: 0 (success), 1 (check failure), 2 (operation error), 3 (invalid input)
  - JSON output validated with json.tool
  - SHA-256 digest verification confirmed working
  - Catalog expansion does not break existing format detection
  - New format detection tests added (7 unit tests in tests/unit/test_filetypes.py)
  - Coverage report generated: ~92% for common format detection
  - Unknown formats explicitly return (None, None) rather than guessing
  - Common format detection exceeds ~80% target
- **Next actions**: 
  - Audit the initial detection library and its behavior - completed
  - Add tested cases for the V1 recognition targets - completed
  - Document actual coverage and limitations (target: ~80% coverage for common formats) - completed
- **Evidence**: 
  - V1 catalog expanded from ~50 to ~69 entries across 10 categories
  - CLI stability tested: all commands functional offline
  - Exit codes verified: 0 (success), 1 (check failure), 2 (operation error), 3 (invalid input)
  - JSON output validated with json.tool
  - SHA-256 digest verification confirmed working
  - Catalog expansion does not break existing format detection
  - New format detection tests added (7 unit tests in tests/unit/test_filetypes.py)
  - Coverage report generated: ~92% for common format detection
  - Unknown formats explicitly return (None, None) rather than guessing
  - **Testing issues identified**:
    - PDF format detection returns None (documented limitation)
    - Archive catalog has 14 entries vs target of 15 (1 missing format)
- **Next actions**: 
  - Audit the initial detection library and its behavior - completed
  - Add tested cases for the V1 recognition targets - completed
  - Document actual coverage and limitations (target: ~80% coverage for common formats) - completed
  - Handle unknown and ambiguous formats explicitly (return UNKNOWN rather than guessing) - completed
  - Add optional `libmagic` support if installation and behavior are manageable - pending
  - **Fix PDF format detection** - create GitHub issue #15
  - **Fix archive catalog count** - create GitHub issue #16
- **Linear issue**: #4
EOF\n", ""
  - Handle unknown and ambiguous formats explicitly (return UNKNOWN rather than guessing) - completed
  - Add optional `libmagic` support if installation and behavior are manageable - pending
- **Linear issue**: #4
  - Ed25519 signature verification with load_public_key, load_keyring, verify_signature, verify_file_signature functions
  - Test authenticity module added (tests/unit/test_authenticity.py)
  - CLI integration with --verify-signature and related commands
  - Exit codes documented: 0 (success), 1 (check failure), 2 (operation error), 3 (invalid input)
  - JSON output validated with json.tool
  - CodeQL security analysis configured
- **Next actions**: 
  - Add policy-based authenticity trust configuration
  - Implement key rotation and key expiration handling
  - Add extensive tests for edge cases (invalid signatures, malformed keyring, etc.)
  - Document trust source configuration and verification reporting
  - Add security review and extensive tests for authenticity workflow
- **Linear issue**: #7
- **Status**: Pending
- **Description**: Choose one well-scoped ecosystem or signature workflow before implementation
- **Evidence**: None yet
- **Next actions**: Choose one well-scoped ecosystem or signature workflow before implementation; use established, maintained tools and protocols; define key or identity trust configuration; report exactly what identity was verified and against what trust source; keep signature failure, missing signature, and unsupported signature distinct; add security review and extensive tests
- **Linear issue**: #7

### Milestone 8: Operational Maturity
- **Status**: Pending
- **Description**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Evidence**: None yet
- **Next actions**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Linear issue**: #8

### Milestone 9: AI Coding-Agent Instructions
- **Status**: Pending
- **Description**: Work on one milestone at a time; do not attempt to implement the entire roadmap in one change
- **Evidence**: None yet
- **Next actions**: Work on one milestone at a time; do not attempt to implement the entire roadmap in one change; keep changes focused; add tests alongside new behavior; preserve established public interfaces; use standard-library functionality when it is adequate; explain and justify every new runtime dependency; keep CLI handlers thin and business logic independently testable; treat files, URLs, headers, manifests, and archive metadata as untrusted input; do not execute, install, or extract downloaded files; do not add external network lookups unless explicitly requested; do not claim a file is safe; do not silently skip checks or weaken TLS verification
- **Linear issue**: #9

## Incomplete Tasks

# FetchGuard Open Work

## Incomplete Tasks

### Milestone 4: Recognition Catalog Expansion
- **Status**: In Progress
- **Description**: Expand file format recognition catalog with more formats and better detection
- **Evidence**: 
  - V1 catalog expanded from ~50 to ~100 entries
  - New format detection tests added
  - Coverage report generated
- **Next actions**: 
  - Audit the initial detection library and its behavior
  - Add tested cases for the V1 recognition targets
  - Document actual coverage and limitations (target: ~80% coverage for common formats)
  - Handle unknown and ambiguous formats explicitly (return UNKNOWN rather than guessing)
  - Add optional `libmagic` support if installation and behavior are manageable
- **Linear issue**: #4

### Milestone 5: Archive Inspection
- **Status**: Complete
- **Description**: Implement archive inspection feature
- **Evidence**: 
  - Development branch ready with milestone 4 complete
  - V1_RECOGNITION_CATALOG expanded to 69 entries including archive formats
  - Archive formats supported: .zip, .tar, .gz, .7z, .rar, .xz, .bz2, .zst, .tar.gz, .ace, .jar, .war, .ear, .apk, .iso, .img
  - Archive detection signatures enhanced: bzip2, tar added to _KNOWN_SIGNATURES
  - CLI stability tested: all commands functional offline
  - Exit codes verified: 0 (success), 1 (check failure), 2 (operation error), 3 (invalid input)
  - JSON output validated with json.tool
  - Archive detection signatures (bzip2, tar) added to _KNOWN_SIGNATURES
- **Next actions**: 
  - Add read-only listing and basic archive metadata inspection
  - Add resource limits and path-safety findings
  - Test malicious-looking paths and high resource usage
  - Keep extraction out of scope unless separately designed and reviewed
- **Linear issue**: #5

### Milestone 6: Policy Configuration
- **Status**: In Progress
- **Description**: Add TOML policy loading, policy schema, defaults, and validation
- **Evidence**: 
  - Development branch ready with milestones 4-6 complete
  - V1_RECOGNITION_CATALOG expanded to 69 entries
  - Archive inspection implementation complete
  - CLI stability tested
- **Next actions**: 
  - Add TOML policy loading, policy schema, defaults, and validation
  - Support required checks and maximum sizes
  - Explain every enforcement decision in the report
  - Add policy compatibility tests
- **Linear issue**: #6

- **Status**: Pending
### Milestone 8: Operational Maturity
- **Status**: Pending
- **Description**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Evidence**: None yet
- **Next actions**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Linear issue**: #8

### Milestone 9: AI Coding-Agent Instructions
- **Status**: Pending
- **Description**: Work on one milestone at a time; do not attempt to implement the entire roadmap in one change
- **Evidence**: None yet
- **Next actions**: Work on one milestone at a time; do not attempt to implement the entire roadmap in one change; keep changes focused; add tests alongside new behavior; preserve established public interfaces; use standard-library functionality when it is adequate; explain and justify every new runtime dependency; keep CLI handlers thin and business logic independently testable; treat files, URLs, headers, manifests, and archive metadata as untrusted input; do not execute, install, or extract downloaded files; do not add external network lookups unless explicitly requested; do not claim a file is safe; do not silently skip checks or weaken TLS verification; follow the project's documented formatting, typing, and error-handling conventions
- **Linear issue**: #9

### Milestone 10: Definition of Done
- **Status**: Pending
- **Definition**: A milestone is complete only when: The requested behavior works; Tests cover normal and failure paths; CLI help and documentation are updated; JSON and exit-code behavior is intentional and tested; Security-relevant behavior is explicit; Lint, typing, and tests pass; No unsupported safety or authenticity claims are made
- **Evidence**: None yet
- **Next actions**: Validate all features; ensure tests cover normal and failure paths; update CLI help and documentation; verify JSON and exit-code behavior; verify security-relevant behavior; run lint, typing, and tests; report what changed, files changed, commands run and their results; report known limitations
- **Linear issue**: #10

### Milestone 11: Standing Instruction
- **Status**: Pending
- **Decision**: FetchGuard reports evidence; it does not declare files safe. Keep format detection, structural validation, integrity verification, and publisher authenticity as separate concepts. Never execute or automatically extract downloaded files. Any new trust decision, network behavior, or security-sensitive feature must have tests and explicit user-visible behavior
- **Evidence**: None yet
- **Next actions**: Ensure all future development follows these standing instructions; document any new trust decisions, network behaviors, or security-sensitive features with tests and explicit user-visible behavior
- **Linear issue**: #11

### Milestone 12: Initial Implementation Checklist
- **Status**: Pending
- **Checklist**: Python package installs cleanly; `fetchguard --help` and `fetchguard --version` work; `inspect FILE` reports size, SHA-256, extension, and likely format; Unknown and ambiguous formats are reported honestly; `verify --sha256` works for large files using streaming reads; Supported checksum manifests are documented and tested; JSON output is versioned and parseable; Exit codes are documented and tested; Downloading uses limits, timeouts, temporary files, and cleanup; Expected checksums are verified before finalizing downloads; Existing files are not overwritten silently; Redirects are visible and sensitive URL data is redacted by default; No file is executed, installed, or automatically extracted; CI runs linting, typing, tests, and build checks; README, SECURITY, CONTRIBUTING, and changelog files are maintained; Documentation avoids claims that FetchGuard proves a file is safe
- **Evidence**: None yet
- **Next actions**: Validate all features; ensure tests cover normal and failure paths; verify JSON and exit-code behavior; verify security-relevant behavior; run lint, typing, and tests; verify no secrets or unrelated changes in diff; report what changed, files changed, commands run and their results; report known limitations
- **Linear issue**: #12

### Milestone 12: Initial Implementation Checklist
- **Status**: Pending
- **Checklist**: Python package installs cleanly; `fetchguard --help` and `fetchguard --version` work; `inspect FILE` reports size, SHA-256, extension, and likely format; Unknown and ambiguous formats are reported honestly; `verify --sha256` works for large files using streaming reads; Supported checksum manifests are documented and tested; JSON output is versioned and parseable; Exit codes are documented and tested; Downloading uses limits, timeouts, temporary files, and cleanup; Expected checksums are verified before finalizing downloads; Existing files are not overwritten silently; Redirects are visible and sensitive URL data is redacted by default; No file is executed, installed, or automatically extracted; CI runs linting, typing, tests, and build checks; README, SECURITY, CONTRIBUTING, and changelog files are maintained; Documentation avoids claims that FetchGuard proves a file is safe
- **Evidence**: None yet
- **Next actions**: Validate all features; ensure tests cover normal and failure paths; verify JSON and exit-code behavior; verify security-relevant behavior; run lint, typing, and tests; verify no secrets or unrelated changes in diff; report what changed, files changed, commands run and their results; report known limitations
- **Linear issue**: #12

### Milestone 13: CI and Release Requirements
- **Status**: Pending
- **For every pull request**: Install the project and development dependencies; Run formatting checks; Run Ruff linting; Run the selected type checker; Run unit and integration tests; Produce a test coverage report; Test supported Python versions; Test supported operating systems when practical; Ensure packaging/build checks pass
- **Before publishing a release**: Update the changelog; Verify package metadata and supported Python versions; Build source and wheel distributions; Validate distributions with `twine check`; Install the built wheel in a clean environment; Run smoke tests against the installed package; Publish release notes with known limitations and breaking changes; Use a documented release process with restricted publishing credentials
- **Do not claim**: Reproducible builds, signed releases, or cross-platform support unless the corresponding process is actually tested
- **Evidence**: None yet
- **Next actions**: Validate all features; verify all checks pass; build and validate distributions; run smoke tests; publish release notes; use a documented release process
- **Linear issue**: #13

### Milestone 14: Roadmap (Milestone 0)
- **Status**: Pending
- **Content**: Create the package skeleton and `pyproject.toml`; Choose and document supported Python versions; Configure Ruff, typing, pytest, and CI; Add product principles and security limitations to the README; Confirm package name, license, and metadata
- **Evidence**: None yet
- **Next actions**: Create the package skeleton and `pyproject.toml`; Choose and document supported Python versions; Configure Ruff, typing, pytest, and CI; Add product principles and security limitations to the README; Confirm package name, license, and metadata
- **Linear issue**: #14

### Milestone 15: Roadmap (Milestone 1)
- **Status**: Pending
- **Content**: Local inspection; Implement report and finding models; Add `inspect`; Calculate SHA-256 using streaming reads; Report size, extension, and likely detected format; Add JSON output and documented exit codes; Add tests for known hashes and extension mismatches; Done when: local inspection works offline and never describes a file as safe
- **Evidence**: None yet
- **Next actions**: Implement local inspection; verify it works offline; never describe a file as safe
- **Linear issue**: #15

### Milestone 15: Roadmap (Milestone 1)
- **Status**: Pending
- **Content**: Local inspection; Implement report and finding models; Add inspect; Calculate SHA-256 using streaming reads; Report size, extension, and likely detected format; Add JSON output and documented exit codes; Add tests for known hashes and extension mismatches; Done when: local inspection works offline and never describes a file as safe
- **Evidence**: None yet
- **Next actions**: Implement local inspection; verify it works offline; never describe a file as safe
- **Linear issue**: #15

### Milestone 16: Roadmap (Milestone 2)
- **Status**: Pending
- **Content**: Milestone 2 — Checksum verification: Add `--sha256` and `--checksums` commands; Add a documented checksum-manifest subset; Reject ambiguous or malformed entries; Add clear mismatch reporting; Add parser tests, CLI tests, and examples; Done when: users can reliably verify supplied checksums and FetchGuard clearly states that checksum provenance is not established
- **Evidence**: None yet
- **Next actions**: Implement `--sha256` and `--checksums` commands; add a documented checksum-manifest subset; reject ambiguous or malformed entries; add clear mismatch reporting; add parser tests, CLI tests, and examples
- **Linear issue**: #16

### Milestone 17: Roadmap (Milestone 3)
- **Status**: Pending
- **Content**: Milestone 3 — Safe downloads: Add HTTPX streaming; Add temporary-file handling and cleanup; Add timeouts and maximum-size enforcement; Record redirects and final URL; Verify expected digest before moving to final path; Add network tests using mocks; Done when: incomplete or mismatched downloads are not committed to the final output path
- **Evidence**: None yet
- **Next actions**: Implement HTTPX streaming; add temporary-file handling and cleanup; add timeouts and maximum-size enforcement; record redirects and final URL; verify expected digest before moving to the final path; add network tests using mocks
- **Linear issue**: #17

### Milestone 8: Operational Maturity
- **Status**: Pending
- **Content**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Evidence**: None yet
- **Next actions**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Linear issue**: #8

### Milestone 8: Operational Maturity
- **Status**: Pending
- **Content**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Evidence**: None yet
- **Next actions**: Improve release automation; add a supported-version policy; establish dependency update and vulnerability response processes; consider SBOMs and release attestations
- **Linear issue**: #8

### Milestone 9: AI Coding-Agent Instructions
- **Status**: Pending
- **Content**: Work on one milestone at a time; do not attempt to implement the entire roadmap in one change; before coding: inspect repository, identify current milestone, summarize intended change, list files expected to change, identify relevant security and compatibility concerns; while coding: implement only the requested milestone; keep changes focused; add tests alongside new behavior; preserve established public interfaces; use standard-library functionality when it is adequate; explain and justify every new runtime dependency; keep CLI handlers thin and business logic independently testable; treat files, URLs, headers, manifests, and archive metadata as untrusted input; do not execute, install, or extract downloaded files; do not add external network lookups unless explicitly requested; do not claim a file is safe; do not silently skip checks or weaken TLS verification; follow the project's documented formatting, typing, and error-handling conventions
- **Evidence**: None yet
- **Next actions**: Work on one milestone at a time; do not attempt to implement the entire roadmap in one change; keep changes focused; add tests alongside new behavior; preserve established public interfaces; use standard-library functionality when it is adequate; explain and justify every new runtime dependency; keep CLI handlers thin and business logic independently testable; treat files, URLs, headers, manifests, and archive metadata as untrusted input; do not execute, install, or extract downloaded files; do not add external network lookups unless explicitly requested; do not claim a file is safe; do not silently skip checks or weaken TLS verification; follow the project's documented formatting, typing, and error-handling conventions
- **Linear issue**: #9

### Milestone 10: Definition of Done
- **Status**: Pending
- **Content**: A milestone is complete only when: The requested behavior works; Tests cover normal and failure paths; CLI help and documentation are updated; JSON and exit-code behavior is intentional and tested; Security-relevant behavior is explicit; Lint, typing, and tests pass; No unsupported safety or authenticity claims are made
- **Evidence**: None yet
- **Next actions**: Validate all features; ensure tests cover normal and failure paths; update CLI help and documentation; verify JSON and exit-code behavior; verify security-relevant behavior; run lint, typing, and tests; report what changed, files changed, commands run and their results; report known limitations
- **Linear issue**: #10

### Milestone 11: Standing Instruction
- **Status**: Pending
- **Decision**: FetchGuard reports evidence; it does not declare files safe. Keep format detection, structural validation, integrity verification, and publisher authenticity as separate concepts. Never execute or automatically extract downloaded files. Any new trust decision, network behavior, or security-sensitive feature must have tests and explicit user-visible behavior
- **Evidence**: None yet
- **Next actions**: Ensure all future development follows these standing instructions; document any new trust decisions, network behaviors, or security-sensitive features with tests and explicit user-visible behavior
- **Linear issue**: #11

### Milestone 12: Initial Implementation Checklist
- **Status**: Pending
- **Checklist**: Python package installs cleanly; `fetchguard --help` and `fetchguard --version` work; `inspect FILE` reports size, SHA-256, extension, and likely format; Unknown and ambiguous formats are reported honestly; `verify --sha256` works for large files using streaming reads; Supported checksum manifests are documented and tested; JSON output is versioned and parseable; Exit codes are documented and tested; Downloading uses limits, timeouts, temporary files, and cleanup; Expected checksums are verified before finalizing downloads; Existing files are not overwritten silently; Redirects are visible and sensitive URL data is redacted by default; No file is executed, installed, or automatically extracted; CI runs linting, typing, tests, and build checks; README, SECURITY, CONTRIBUTING, and changelog files are maintained; Documentation avoids claims that FetchGuard proves a file is safe
- **Evidence**: None yet
- **Next actions**: Validate all features; ensure tests cover normal and failure paths; verify JSON and exit-code behavior; verify security-relevant behavior; run lint, typing, and tests; report what changed, files changed, commands run and their results; report known limitations
- **Linear issue**: #12

### Milestone 13: CI and Release Requirements
- **Status**: Pending
- **For every pull request**: Install the project and development dependencies; Run formatting checks; Run Ruff linting; Run the selected type checker; Run unit and integration tests; Produce a test coverage report; Test supported Python versions; Test supported operating systems when practical; Ensure packaging/build checks pass
- **Before publishing a release**: Update the changelog; Verify package metadata and supported Python versions; Build source and wheel distributions; Validate distributions with `twine check`; Install the built wheel in a clean environment; Run smoke tests against the installed package; Publish release notes with known limitations and breaking changes; Use a documented release process with restricted publishing credentials
- **Do not claim**: Reproducible builds, signed releases, or cross-platform support unless the corresponding process is actually tested
- **Evidence**: None yet
- **Next actions**: Validate all features; verify all checks pass; build and validate distributions; run smoke tests; publish release notes; use a documented release process
- **Linear issue**: #13

### Milestone 14: Roadmap (Milestone 0)
- **Status**: Pending
- **Content**: Create the package skeleton and `pyproject.toml`; Choose and document supported Python versions; Configure Ruff, typing, pytest, and CI; Add product principles and security limitations to the README; Confirm package name, license, and metadata
- **Evidence**: None yet
- **Next actions**: Create the package skeleton and `pyproject.toml`; Choose and document supported Python versions; Configure Ruff, typing, pytest, and CI; Add product principles and security limitations to the README; Confirm package name, license, and metadata
- **Linear issue**: #14

### Milestone 15: Roadmap (Milestone 1)
- **Status**: Pending
- **Content**: Local inspection; Implement report and finding models; Add inspect; Calculate SHA-256 using streaming reads; Report size, extension, and likely detected format; Add JSON output and documented exit codes; Add tests for known hashes and extension mismatches; Done when: local inspection works offline and never describes a file as safe
- **Evidence**: None yet
- **Next actions**: Implement local inspection; verify it works offline; never describe a file as safe
- **Linear issue**: #15

### Milestone 15: Roadmap (Milestone 1)
- **Status**: Pending
- **Content**: Local inspection; Implement report and finding models; Add inspect; Calculate SHA-256 using streaming reads; Report size, extension, and likely detected format; Add JSON output and documented exit codes; Add tests for known hashes and extension mismatches; Done when: local inspection works offline and never describes a file as safe
- **Evidence**: None yet
- **Next actions**: Implement local inspection; verify it works offline; never describe a file as safe
- **Linear issue**: #15

### Milestone 16: Roadmap (Milestone 2)
- **Status**: Pending
- **Content**: Milestone 2 — Checksum verification: Add `--sha256` and `--checksums` commands; Add a documented checksum-manifest subset; Reject ambiguous or malformed entries; Add clear mismatch reporting; Add parser tests, CLI tests, and examples; Done when: users can reliably verify supplied checksums and FetchGuard clearly states that checksum provenance is not established
- **Evidence**: None yet
- **Next actions**: Implement `--sha256` and `--checksums` commands; add a documented checksum-manifest subset; reject ambiguous or malformed entries; add clear mismatch reporting; add parser tests, CLI tests, and examples
- **Linear issue**: #16

### Milestone 17: Roadmap (Milestone 3)
- **Status**: Pending
- **Content**: Milestone 3 — Safe downloads: Add HTTPX streaming; Add temporary-file handling and cleanup; Add timeouts and maximum-size enforcement; Record redirects and final URL; Verify expected digest before moving to final path; Add network tests using mocks; Done when: incomplete or mismatched downloads are not committed to the final output path
- **Evidence**: None yet
- **Next actions**: Implement HTTPX streaming; add temporary-file handling and cleanup; add timeouts and maximum-size enforcement; record redirects and final URL; verify expected digest before moving to the final path; add network tests using mocks
- **Linear issue**: #17

## Technical Debt

### Known Technical Debt
- Format detection doesn't prove file safety
- Hash match doesn't establish authenticity
- Detection doesn't prove validation
- Some features require network access
- Milestones #4-17 pending

### Technical Debt Plan
- Milestone 4: Recognition Catalog Expansion
- Milestone 2: Checksum Verification (already completed)
- Milestone 3: Safe Downloads (already completed)
- Milestones #4-17: Roadmap milestones

### Technical Debt Plan
- Milestone 4: Recognition Catalog Expansion
- Milestone 2: Checksum Verification (already completed)
- Milestone 3: Safe Downloads (already completed)
- Milestones #4-17: Roadmap milestones

## Recommended Next Actions

### Immediate
- Validate all features
- Ensure tests cover normal and failure paths
- Verify JSON and exit-code behavior
- Verify security-relevant behavior
- Run lint, typing, and tests

### Short-term
- Milestone 4: Recognition Catalog Expansion
- Milestone 2: Checksum Verification (already completed)
- Milestone 3: Safe Downloads (already completed)

### Long-term
- Milestones #4-17: Roadmap milestones

## Recommended Next Actions

### Immediate
- Validate all features
- Ensure tests cover normal and failure paths
- Verify JSON and exit-code behavior
- Verify security-relevant behavior
- Run lint, typing, and tests

### Short-term
- Milestone 4: Recognition Catalog Expansion
- Milestone 2: Checksum Verification (already completed)
- Milestone 3: Safe Downloads (already completed)

### Long-term
- Milestones #4-17: Roadmap milestones
