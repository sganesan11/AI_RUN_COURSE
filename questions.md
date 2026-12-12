# Questions & Verification Report (`questions.md`)

## Q1: Where is the grouping rule?
1. **Files Read:** `src/logsum.py`, `spec.md`
2. **Plain-Language Answer:** Events are grouped together by creating a composite key combining the normalised service name and normalised log level (`key = (service, level)`). This key indexes into a default dictionary (`groups`) which aggregates event counts and timestamps.
3. **File-Line Citations:** 
   - `src/logsum.py:65` (`key = (service, level)`)
   - `src/logsum.py:66` (`g = groups[key]`)
   - `spec.md:23-24` (`Events are grouped by the composite key: service + level.`)
4. **Unverifiable Items:** None.

## Q2: How is missing level handled?
1. **Files Read:** `src/logsum.py`, `spec.md`
2. **Plain-Language Answer:** When a log event has a missing or empty log level field, the `normalise_level` helper function catches it and returns `"UNKNOWN"`.
3. **File-Line Citations:**
   - `src/logsum.py:34-38` (`def normalise_level(level_str): ... return "UNKNOWN"`)
   - `spec.md:14-16` (`Log Level: ... If missing or empty, normalise to UNKNOWN.`)
4. **Unverifiable Items:** None.

## Q3: How do I run tests and CI locally?
1. **Files Read:** `.github/workflows/ci.yml`, `tests/test_logsum.py`
2. **Plain-Language Answer:** You can run unit tests locally by executing `pytest -v` in your terminal. For linting, you can run `ruff check .`. Server-side CI automatically executes these same steps on every push and pull request as defined in the GitHub Actions workflow.
3. **File-Line Citations:**
   - `.github/workflows/ci.yml:25-34` (Defines `ruff check .` and `pytest -v` execution steps)
   - `tests/test_logsum.py:1-20` (Pytest test suite structure)
4. **Unverifiable Items:** None.

---

## Verification Section
- **Q1 Verification:** 
  - Citation `src/logsum.py:65-66`: **Correct.** Line 65 defines `key = (service, level)` and line 66 assigns `g = groups[key]`.
  - Citation `spec.md:23-24`: **Correct.** Section 5 of the spec explicitly states the composite grouping rule.
- **Q2 Verification:**
  - Citation `src/logsum.py:34-38`: **Correct.** Lines 34-38 implement `normalise_level` which checks if `level_str` is empty/missing and returns `"UNKNOWN"`.
  - Citation `spec.md:14-16`: **Correct.** Section 4 normalisation rule for missing log level.
- **Q3 Verification:**
  - Citation `.github/workflows/ci.yml:25-34`: **Correct.** Lines 29-34 show exact commands `ruff check .` and `pytest -v`.
  - Citation `tests/test_logsum.py:1-20`: **Correct.** Standard pytest test structure.
- **Overall Verdict:** All citations and code claims have been manually opened, inspected, and verified as accurate with zero citation drift.

