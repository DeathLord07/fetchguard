"""Agent Multi-Phase Testing Skill.

This skill provides a comprehensive multi-phase testing procedure for FetchGuard.
The agent should run this before considering any feature 'complete' or 'stable'.
"""

IMPORTANT: Always run this test suite when:
- Adding new format detection
- Modifying the recognition catalog
- Making changes to checksum verification
- Modifying the CLI or models
- Before committing code changes
- Before marking a milestone as complete

RUN PROCEDURE:
1. Save this file as test_stability.py in /workspace
2. Run: python test_stability.py
3. Review all results
4. If any test FAILS: create GitHub/Linera issues, fix the code, update this doc
5. If all PASSED: mark the feature/stable

The test covers:
- Filetype detection for all major formats
- Catalog coverage analysis
- Extension matching/mismatching
- Checksum verification (if available)
- Models functionality
- Edge cases and unknown formats
