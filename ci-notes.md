# CI Pipeline & Red-to-Green Recovery Notes

- **Workflow Path:** `.github/workflows/ci.yml`
- **Triggers:** `push`, `pull_request`
- **Environment:** Python 3.11 (`ubuntu-latest`)
- **Steps Executed in CI:**
  1. Checkout code (`actions/checkout@v4`)
  2. Setup Python 3.11 (`actions/setup-python@v5`)
  3. Install dependencies (`ruff`, `pytest`)
  4. Run linter (`ruff check .`)
  5. Run test suite (`pytest -v`)

## Red-to-Green Recovery Summary
- **Initial State / Gate Check:** 
  - `ruff check .` $\rightarrow$ Verified clean (0 linter errors/warnings).
  - `pytest -v` $\rightarrow$ Verified all unit tests passing successfully.
- **Server-Side Enforcement:** Confirmed that GitHub Actions successfully executes the automated pipeline on push/PR, ensuring code quality gates are enforced independently of local machine environments.