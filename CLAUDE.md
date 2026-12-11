# CLAUDE.md

## Project Context
Tiny CLI tool that summarises synthetic `events.csv` logs.

## Conventions
- Source code: `src/`
- Tests: `tests/`
- Data files: `data/`

## Utilities to Prefer
- Python 3.11 standard library
- `ruff` (linting & formatting)
- `pytest` (testing)

## Escalation Gates
- Stop before adding any new external dependencies.
- Synthetic data only (no real production data or PII).
- Never overwrite `spec.md` after sign-off without explicit human approval.
