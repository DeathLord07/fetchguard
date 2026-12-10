# FetchGuard

`FetchGuard` is a Python 3.13 command-line tool for inspecting downloaded files. It reports detected formats, extension mismatches, SHA-256 hashes, and supplied checksum evidence.

FetchGuard provides evidence—not a safety or authenticity guarantee.

## Key Principles

- Format detection is not file validation.
- A hash match does not establish authenticity or trust.
- An unknown or unsupported check remains unknown rather than becoming a pass.
- Local inspection and verification do not require network access.
- Downloads use TLS verification, limits, timeouts, and temporary files.
- Existing destination files are not overwritten unless explicitly requested.

## Features

- Inspect local files for size, SHA-256, extension, and detected format
- Warn about possible extension mismatches
- Verify files against a supplied SHA-256 digest
- Verify files against SHA-256 checksum manifests
- Download files with configurable size and timeout limits
- Protect existing destination files from accidental overwrite
- Emit human-readable or JSON reports
- Preserve distinct success, check-failure, operation-error, and usage-error exit codes

## Requirements

- Python 3.13 or newer
- Hatchling for package builds
- No runtime network access is required for local inspection or verification

## Installation

To download the FetchGuard repository, use this git command:

```bash
git clone https://github.com/DeathLord07/fetchguard.git
```

This will clone the repository to your local machine. After cloning, you can navigate into the directory and work with the code:

```bash
cd fetchguard
```

From the repository root:

```bash
python -m pip install -e .
```

This installs the `fetchguard` command.

For development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Quick Start

Inspect a file:

```bash
fetchguard inspect ./downloads/example.zip
```

Inspect and emit JSON:

```bash
fetchguard inspect ./downloads/example.zip --json
```

Verify a file against a SHA-256 digest:

```bash
fetchguard verify ./downloads/example.zip --sha256 64_CHARACTER_SHA256_DIGEST
```

Verify against a checksum manifest:

```bash
fetchguard verify ./downloads/example.zip --checksums SHA256SUMS
```

Verify without supplying evidence:

```bash
fetchguard verify ./downloads/example.zip
```

Download a file:

```bash
fetchguard fetch https://example.org/example.zip \
  --output ./downloads/example.zip \
  --sha256 64_CHARACTER_SHA256_DIGEST
```

Use `--overwrite` to replace an existing destination intentionally.

## Command Reference

| Command | Purpose |
|---------|---------|
| `fetchguard inspect FILE` | Report file size, SHA-256, detected format, and extension mismatch findings |
| `fetchguard verify FILE` | Report that integrity evidence was not supplied |
| `fetchguard verify FILE --sha256 DIGEST` | Verify the file against one SHA-256 digest |
| `fetchguard verify FILE --checksums MANIFEST` | Verify the file against a SHA-256 manifest |
| `fetchguard fetch URL --output FILE` | Stream a download to a destination |
| `fetchguard --version` | Display the installed version |

Run `fetchguard --help` or `fetchguard <command> --help` for command-specific options.

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Successful completion or inconclusive integrity verification |
| `1` | A supplied check failed |
| `2` | An operation or download error occurred |
| `3` | Invalid input or usage |\n| `4` | Requested verification evidence was unavailable or inconclusive |

## JSON Output

Commands support `--json` where documented:

```bash
fetchguard inspect ./downloads/example.zip --json
fetchguard verify ./downloads/example.zip --sha256 64_CHARACTER_SHA256_DIGEST --json
fetchguard fetch https://example.org/example.zip --output ./downloads/example.zip --json
```

JSON reports provide versioned, machine-readable results. Their exact schema should be considered unstable until a compatibility policy is established.

## Download Security

The `fetch` command supports:

- Configurable socket timeout (the current urllib transport applies the stricter of the configured connect/read values; independent phase-specific timeouts are not yet implemented)
- Maximum download size limits
- TLS certificate verification
- Redirect reporting
- Redaction of sensitive URL data
- Rejection of existing destination files unless `--overwrite` is supplied
- Temporary-file cleanup
- Verification before the download is finalized
- No automatic execution or extraction

URL user-info is rejected. Credential-like query parameters are redacted in reports; avoid placing secrets in URLs.

## Repository Layout

The repository uses a root-level Python package. The layout below highlights the application, tests, project automation, and agent documentation.

```text
fetchguard/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── dependabot/
│   ├── project/
│   └── workflows/
├── docs/
│   └── agent/
│       ├── getting-started/
│       ├── history/
│       ├── reference/
│       ├── standards/
│       └── workflows/
├── fetchguard/
│   ├── __init__.py
│   ├── __main__.py
│   ├── authenticity.py
│   ├── checksums.py
│   ├── cli.py
│   ├── config.py
│   ├── downloader.py
│   ├── filetypes.py
│   ├── hashing.py
│   ├── models.py
│   └── reporting.py
├── tests/
│   ├── integration/
│   └── unit/
├── AGENTS.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── LICENSE
├── README.md
├── SECURITY.md
├── pyproject.toml
└── test_stability.py
```

Agent-facing repository guidance is maintained under `docs/agent/`; start with its [documentation index](docs/agent/INDEX.md). The detailed [repository structure reference](docs/agent/reference/REPOSITORY_STRUCTURE.md) records the documentation layout and repository organization.

## Development

Run formatting, linting, type checks, and tests:

```bash
ruff format .
ruff check .
mypy fetchguard tests
pytest
```

Tests should use temporary directories and deterministic fixtures. Network behavior should be mocked rather than dependent on external services.

## Roadmap

The initial implementation is version `0.1.0`.

The current release includes:

- Local file inspection
- SHA-256 verification
- Checksum-manifest verification
- Secure HTTP downloads
- Human and JSON output
- Version and exit-code reporting

Future work is tracked in GitHub Issues:

- [Recognition catalog expansion](https://github.com/DeathLord07/fetchguard/issues/5)
- [Archive inspection](https://github.com/DeathLord07/fetchguard/issues/4)
- [Policy configuration](https://github.com/DeathLord07/fetchguard/issues/8)
- [Authenticity verification](https://github.com/DeathLord07/fetchguard/issues/9)
- [Operational maturity](https://github.com/DeathLord07/fetchguard/issues/10)
- [CI and release requirements](https://github.com/DeathLord07/fetchguard/issues/13)

Milestone status should be read directly from the linked issues and may change as implementation progresses.

## Reporting Security Issues

Please follow the [security policy](https://github.com/DeathLord07/fetchguard/blob/main/SECURITY.md).

Do not use public GitHub issues for reports containing sensitive vulnerability details.

## Contributing

Contributions are welcome. Please keep changes focused, add tests for normal and failure paths, and avoid unsupported claims that a file is safe or authentic.

## License

FetchGuard is licensed under the [MIT License](https://github.com/DeathLord07/fetchguard/blob/main/LICENSE).
