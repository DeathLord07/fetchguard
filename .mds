# FetchGuard Production Standards

## Overview
This document defines the production-grade standards and conventions to follow when developing FetchGuard. It ensures consistency, maintainability, and security across all contributions and releases.

## Code Quality Standards

### Type Annotations
- Use type annotations for all public functions and important internal interfaces
- Keep functions focused and modules cohesive
- Prefer explicit, readable control flow over clever abstractions
- Separate command-line parsing, business logic, and output rendering
- Avoid global mutable state

### Error Handling
- Handle expected errors explicitly
- Avoid broad `except Exception` handling unless there is a carefully justified top-level boundary
- Expected user-facing errors should be handled clearly
- Unexpected programming errors should remain diagnosable during development and be safely reported in production

### Security Standards
- Treat file contents, filenames, URLs, HTTP headers, checksum manifests, and archive metadata as untrusted input
- Stream files and network responses; do not read arbitrarily large content into memory
- Enforce configurable maximum download size
- Use explicit connection and read timeouts
- Keep TLS certificate verification enabled
- Never silently downgrade HTTPS or retry with verification disabled
- Use safe temporary-file creation and reliable cleanup
- Do not follow symlinks unexpectedly
- Validate destination paths and avoid remote-controlled output paths
- Make redirects visible
- Redact sensitive URL query parameters in logs by default
- Never execute, install, or open downloaded files automatically
- Never extract archives automatically
- Keep external reputation lookups opt-in and explain exactly what data is sent
- Ensure local inspect and hash operations work offline
- Fail safely when a check cannot be completed; do not silently skip required checks

### Specifically Avoid
- Claiming "safe" based on extension, signature, checksum match, or absence of known warnings
- Trusting server-provided filenames, MIME types, or checksum files without clearly communicating that they are unverified claims
- Automatically trusting a checksum downloaded from the same unverified location as the artifact
- Automatically overwriting an existing file
- Printing secrets or credentials from URLs into logs
- Uploading files or hashes to third parties by default
- Implementing cryptographic algorithms or signature verification protocols from scratch
- Catching every exception and converting it into a misleading verification result

## Testing Standards

### Unit Tests
- Test each core operation
- Test supported Python versions and all claimed operating systems
- Use deterministic fixtures; do not download real software in tests
- Test failure paths and resource cleanup
- Include property-based tests for parsers and edge cases where valuable
- Keep test output and CI failures actionable
- Establish a meaningful coverage target for core logic, but do not optimize for coverage percentage alone

### Integration Tests
- Invoke the installed CLI entry point
- Check stdout and stderr behavior
- Verify human output and parse JSON output
- Use temporary directories for all test files
- Mock HTTP with HTTPX mock transport or `respx`
- Test redirects, HTTP errors, interrupted responses, timeouts, oversized responses, and cleanup
- Test an existing destination path and explicit overwrite behavior
- Confirm TLS verification is not silently disabled

### Security-Focused Cases
- Unicode and unusual filenames
- Symlinks and permission errors
- Large or slow response streams
- Missing and misleading extensions
- Malformed checksum manifests
- Redirects to unexpected hosts
- URL credentials and sensitive query parameters
- Archive paths containing `..`, absolute paths, and link entries
- Destination paths that already exist
- Malformed or truncated files

### Test Requirements
- Tests must be deterministic and must not require external network access

## Compatibility Standards

### Python Versions
- Define supported Python versions explicitly
- Test packaging on Linux, macOS, and Windows before claiming cross-platform support
- Document platform-specific limitations
- Avoid relying on undocumented operating-system behavior

### Dependencies
- Keep dependencies minimal and reviewed
- Use locked dependencies in CI
- Update dependencies intentionally and test upgrades
- Configure automated dependency update PRs if repository tooling supports them
- Use standard release practices and publish reproducible build artifacts where feasible

## Documentation Standards

Maintain the following documentation files:
- `README.md` — purpose, installation, examples, limitations
- `SECURITY.md` — vulnerability reporting and supported versions
- `CONTRIBUTING.md` — local setup, tests, style, and contribution process
- `CHANGELOG.md` — notable user-visible changes
- CLI reference — command options, JSON behavior, and exit codes
- Format support documentation — recognized formats, tested coverage, and known limitations

## Dependency and Supply-Chain Hygiene

### Dependency Management
- Keep dependencies minimal and reviewed
- Use locked dependencies in CI
- Update dependencies intentionally and test upgrades
- Configure automated dependency update PRs if repository tooling supports them
- Use standard release practices and publish reproducible build artifacts where feasible

### SBOM and Attestations
- Add an SBOM and artifact attestations only after the release workflow is stable
- Configure automated SBOM generation in CI
- Sign release artifacts with reproducible build metadata

## Release Requirements

### CI Checks (per pull request)
- Install the project and development dependencies
- Run formatting checks
- Run Ruff linting
- Run the selected type checker
- Run unit and integration tests
- Produce a test coverage report
- Test supported Python versions
- Test supported operating systems when practical
- Ensure packaging/build checks pass

### Release Checks (before publishing)
- Update the changelog
- Verify package metadata and supported Python versions
- Build source and wheel distributions
- Validate distributions with `twine check`
- Install the built wheel in a clean environment
- Run smoke tests against the installed package
- Publish release notes with known limitations and breaking changes
- Use a documented release process with restricted publishing credentials

### Do Not Claim
- Reproducible builds unless the corresponding process is actually tested
- Signed releases unless the corresponding process is actually tested
- Cross-platform support unless the corresponding process is actually tested

## Milestone Roadmap

The project follows a 17-milestone roadmap. Current status:

**Completed (V1 Core):**
- Milestone 0: Repository and product setup ✅
- Milestone 1: Local inspection ✅
- Milestone 2: Checksum verification ✅
- Milestone 3: Safe downloads ✅

**Remaining Milestones:**
- Milestone 4: Recognition catalog expansion
- Milestone 5: Archive inspection
- Milestone 6: Policy configuration
- Milestone 7: Authenticity verification
- Milestone 8: Operational maturity
- Milestone 9: AI coding-agent instructions
- Milestone 10: Definition of done
- Milestone 12: Initial implementation checklist
- Milestone 13: CI and release requirements
- Milestone 14: Roadmap (Milestone 0)
- Milestone 15: Roadmap (Milestone 1)
- Milestone 16: Roadmap (Milestone 2)
- Milestone 17: Roadmap (Milestone 3)

## Integration Usage Brainstorming

### GitHub Integration
- **Issue Tracking**: Use GitHub Issues for milestone tracking (already implemented with Linear)
- **Pull Request Reviews**: Enforce code quality checks via GitHub Checks
- **Release Automation**: Automate release notes generation from commits
- **SBOM Generation**: Use GitHub's dependency scanning and SBOM generation
- **Artifact Signing**: Configure GitHub Actions to sign released distributions
- **Dependency Review**: Use GitHub's dependency review to catch vulnerable updates
- **Security Advisories**: Automatically create security advisories for discovered vulnerabilities

### Linear Integration
- **Milestone Tracking**: Use Linear milestones to track roadmap progress (already implemented)
- **Workflow Automation**: Automate transitions between milestone states
- **Team Collaboration**: Use Linear teams for role-based access to development tasks
- **Progress Reports**: Generate weekly progress reports from Linear data
- **Dependency on GitHub**: Sync Linear issues with GitHub Issues for bidirectional visibility

### Combined Integration Strategy
1. **GitHub Actions + Linear Webhooks**: Automate milestone updates based on PR status
2. **GitHub Dependabot + Linear**: Track dependency updates as Linear issues
3. **GitHub Codeowners + Linear**: Assign Linear issue owners based on GitHub code ownership
4. **GitHub Projects + Linear**: Sync Linear issues to GitHub Projects for visual workflow management
5. **GitHub Discussions + Linear**: Use GitHub Discussions for community Q&A while Linear tracks internal development

### Production Improvement Ideas
1. **Automated Milestone Updates**: When a PR is merged, automatically update the corresponding Linear milestone
2. **PR Template Integration**: Use GitHub PR templates to require Linear issue references
3. **Daily Dashboard**: Create a dashboard showing FetchGuard's progress through the roadmap milestones
4. **Release Predictability**: Use the milestone completion status to predict release dates
5. **Quality Gates**: Require milestone completion status as a gate for release candidates

### Next Steps
1. Create the `.mds` standards document in the repository
2. Sync Linear issues with GitHub Issues for bidirectional visibility
3. Set up GitHub Actions workflows that update Linear milestones
4. Create the daily dashboard showing roadmap progress
5. Establish the PR template requiring Linear issue references
6. Begin work on Milestone 4: Recognition catalog expansion
