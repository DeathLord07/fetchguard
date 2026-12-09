# FetchGuard Production Standards

## Purpose
These standards apply to FetchGuard code, tests, documentation, and releases. They describe required engineering practices, not claims that every requirement is already implemented.

For file and directory placement, package growth, test mirroring, and automatic documentation synchronization, follow the [repository structure and agent file placement policy](../reference/REPOSITORY_STRUCTURE.md).

## Code Quality
- Add type annotations to public functions and important interfaces.
- Keep functions focused and modules cohesive.
- Prefer explicit control flow and avoid unnecessary global mutable state.
- Separate CLI parsing, application logic, and output rendering.
- Handle expected errors explicitly. Broad exception handling requires a justified boundary and must not hide programming errors.

## Security
- Treat file contents, filenames, URLs, HTTP headers, checksum manifests, and archive metadata as untrusted.
- Stream files and network responses; bound resource consumption.
- Enforce configured download-size limits and explicit connection/read timeouts.
- Keep TLS certificate verification enabled. Never silently downgrade HTTPS or retry with verification disabled.
- Use secure temporary files and reliably clean them up.
- Avoid unexpected symlink following and validate destination paths.
- Make redirects visible and redact credentials and sensitive URL parameters in logs.
- Never execute, install, open, or automatically extract downloaded files.
- Do not upload files or hashes to third parties by default.
- Make external reputation lookups opt-in and disclose what data is sent.
- Fail safely when a required check cannot be completed.

### Claims to Avoid
- Do not call a file safe based only on extension, signature, checksum match, or absence of warnings.
- Do not treat server-provided filenames, MIME types, or checksum files as trusted evidence without qualification.
- Do not treat a checksum obtained from the same untrusted source as independent authenticity evidence.
- Do not implement cryptographic algorithms or signature protocols from scratch without a reviewed design.
- Do not convert missing evidence or skipped checks into a pass.

## Testing
- Add tests for core behavior and meaningful edge cases.
- Use deterministic fixtures; tests should not depend on external network services.
- Test failure paths, resource cleanup, and CLI stdout/stderr behavior.
- Use temporary directories for file-system tests.
- Mock network behavior and cover redirects, HTTP errors, interrupted streams, timeouts, oversized responses, and cleanup where applicable.
- Cover Unicode filenames, permission errors, symlinks, malformed manifests, misleading extensions, and destination conflicts where relevant.
- Test supported Python versions and operating systems before claiming compatibility.
- Keep test output actionable; coverage percentage alone is not a quality measure.

See the [repository structure reference](../reference/REPOSITORY_STRUCTURE.md) for the convention that tests mirror application areas under `tests/unit/` and `tests/integration/`.

## Compatibility and Dependencies
- Declare supported Python versions explicitly in package metadata and documentation.
- Keep dependencies minimal, reviewed, and intentionally updated.
- Use reproducible or locked dependency resolution in CI where practical.
- Document platform-specific limitations.
- Configure automated dependency updates when repository tooling supports them.

## Documentation
Keep documentation accurate and scoped:
- `README.md`: purpose, installation, examples, CLI usage, and limitations.
- `SECURITY.md`: vulnerability reporting policy.
- `CHANGELOG.md`: notable user-visible changes.
- `AGENTS.md` and `docs/agent/`: contributor and agent workflows, standards, and references.
- Document JSON output and exit-code semantics when they are part of the public interface.
- Do not record unverified test results, CI status, issue status, or milestone completion as fact.
- When repository paths or agent-document navigation change, proactively update [the repository structure reference](../reference/REPOSITORY_STRUCTURE.md) and [agent index](../INDEX.md) as required.

## CI and Release
For pull requests, configure and run the checks supported by the project, including formatting, linting, type checking, tests, and package build validation.

Before publishing:
1. Update the changelog.
2. Verify package metadata and supported Python versions.
3. Build source and wheel distributions.
4. Validate distributions and install the built wheel in a clean environment.
5. Run smoke tests against the installed package.
6. Publish release notes with known limitations and breaking changes.
7. Use restricted publishing credentials.

Do not claim reproducible builds, signed releases, or cross-platform support unless the corresponding process has been tested.

## Roadmap and Project Tracking
Milestone and issue status is deliberately excluded from this standards document. Check the live GitHub and Linear records when roadmap status is needed. Standards must not become stale project-status reports.
