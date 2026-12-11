# Context Load Check (`context-load-check.md`)

## Rule File Summary (Loaded from `CLAUDE.md`)

### 1. Project Context
* **Summary:** Tiny CLI tool designed to summarise synthetic `events.csv` log files.
* **Filename Cited:** `CLAUDE.md`

### 2. Conventions
* **Source Code:** Placed in `src/`.
* **Tests:** Placed in `tests/`.
* **Data:** Placed in `data/`.

### 3. Utilities to Prefer
* Python 3.11+ standard library.
* `ruff` for linting and formatting.
* `pytest` for testing.

### 4. Escalation Gates
* Stop and ask before introducing any new external dependencies.
* Restrict usage strictly to synthetic data (zero PII or production data).
* Never overwrite `spec.md` after sign-off without explicit human approval.
