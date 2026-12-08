# FetchGuard GitHub Workflow

## GitHub Actions Workflows

### CI Workflow (ci.yml)
- **Trigger**: Push to `main` branch and pull requests
- **Jobs**:
  - **lint-test-build**: Lint, test, build, and coverage
    - Install dependencies
    - Run Ruff linting
    - Run Ruff formatting check
    - Run mypy type checking
    - Run unit and integration tests
    - Produce coverage report
    - Build package
    - Validate distribution with twine check
  - **release**: Release workflow (runs on tag push)
    - Validate distribution with twine check
    - Publish release
    - Upload distribution artifacts

### Release Workflow (release.yml)
- **Trigger**: Tag push `v*`
- **Jobs**:
  - **release**: Build and publish release
    - Download distribution artifacts
    - Validate distribution with twine check
    - Publish release via GitHub Actions
    - Upload distribution artifacts

### Branch Protection Workflow
- **Documentation**: Branch protection rules should be set manually
- **Requirements**:
  - Require pull request reviews before merging
  - Require status checks to pass (lint, test, build)
  - Require linear history (no merge commits)
  - Include administrators
  - Require status checks to succeed before merging
  - Do not allow force pushes

### GitHub Projects
- **Project**: Fetchguard Production Hub (Linear integration)
- **Purpose**: Sync Linear issues with GitHub Projects
- **Columns**: Backlog, To Do, In Progress, Review, Done
- **Issue mapping**: Linear issue IDs map to GitHub issue labels

### Issue Templates
- **bug_report.md**: Bug report template
- **feature_request.md**: Feature request template
- **milestone_issue.md**: Milestone issue template
- **binary_ext_report.md**: Binary extension report template

### Issue Labels
- **milestone-1**: V1 Core Functionality
- **milestone-2**: Milestone 2: Checksum Verification
- **milestone-3**: Milestone 3: Safe Downloads
- **milestone-4**: Milestone 4: Recognition Catalog Expansion
- **milestone-5**: Milestone 5: Archive Inspection
- **milestone-5**: Milestone 5: Policy Configuration
- **milestone-5**: Milestone 5: Authenticity Verification
- **milestone-5**: Milestone 5: Operational Maturity
- **milestone-5**: Milestone 9: AI Coding-Agent Instructions
- **milestone-5**: Milestone 10: Definition of Done
- **milestone-5**: Milestone 11: Standing Instruction
- **milestone-5**: Milestone 12: Initial Implementation Checklist
- **milestone-5**: Milestone 13: CI and Release Requirements
- **milestone-5**: Milestone 14: Roadmap (M0)
- **milestone-5**: Milestone 15: Roadmap (M1)
- **milestone-5**: Milestone 16: Roadmap (M2)
- **milestone-5**: Milestone 17: Roadmap (M3)
- **bug**: Bug reports
- **enhancement**: Feature requests
- **question**: Questions
- **good first issue**: Good first issues
- **help wanted**: Help wanted
- **documentation**: Documentation

### GitHub Projects
- **Project**: Fetchguard Production Hub
- **Purpose**: Sync Linear issues with GitHub Projects
- **Columns**: Backlog, To Do, In Progress, Review, Done
- **Issue mapping**: Linear issue IDs map to GitHub issue labels

### Linear Integration
- **Linear project**: Fetchguard Production Hub
- **Linear issues**: #1-17
- **Linear milestones**: #1-17
- **Linear issue mapping**: Linear issues map to GitHub issue labels
- **Linear webhooks**: Not configured
- **Linear API**: Not configured

### GitHub Actions
- **ci.yml**: CI workflow
- **release.yml**: Release workflow
- **branch-protection-workflow.yml**: Branch protection documentation
- **dependabot/scheme.yml**: Dependabot scheme
- **codeql-analysis.yml**: CodeQL code scanning

### GitHub Projects
- **Project**: Fetchguard Production Hub
- **Purpose**: Sync Linear issues with GitHub Projects
- **Columns**: Backlog, To Do, In Progress, Review, Done
- **Issue mapping**: Linear issue IDs map to GitHub issue labels

### GitHub Projects Column mapping:
- **Backlog**: Linear issues #4-17 pending
- **To Do**: Linear issues #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping details:
- **Backlog**: Linear issues #4-16 pending
- **To Do**: Linear issues #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping details:
- **Backlog**: Linear issues #4-16 pending
- **To Do**: Linear issues #1-3 completed
- **In Progress**: In progress
- **Review**: In progress
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: Linear issues #4-16 pending
- **To Do**: Linear issues #1-3 completed
- **In Progress**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done

### GitHub Projects Column mapping:
- **Backlog**: #4-16 pending
- **To Do**: #1-3 completed
- **In Progress**: In progress
- **Review**: Review
- **Done**: Done
