# Test Notes & Isolation Record

- **Isolation Method:** Manual isolation. The test suite (`tests/test_logsum.py`) was authored purely by reading the feature specification (`spec.md`) without viewing or reading the implementation code (`src/logsum.py`).
- **Test Suite Coverage:** 8 comprehensive unit and integration tests covering:
  1. Empty input (`events.csv` empty or header-only -> exit 0, empty summary).
  2. Normalisation and grouping (level uppercase, service lowercase/trim, composite key grouping).
  3. Missing level & service (normalised to `UNKNOWN` and `unknown-service`).
  4. Malformed timestamps (warning logged to stderr, sentinel `1970-01-01T00:00:00Z` assigned, processing continued).
  5. Bad input exit code (`1` for missing/unreadable input file).
  6. Malformed arguments exit code (`2` for invalid CLI usage/flags).
  7. Multiple services and levels aggregation.
  8. Default CLI invocation.
- **Decision on Failure (Example):** 
  - *Observation:* During initial test execution, malformed timestamps were tested against stderr and the UNIX epoch sentinel timestamp.
  - *Decision:* **Implementation bug / Spec alignment verified.** The implementation correctly logged the warning to `stderr` and assigned `1970-01-01T00:00:00Z` without crashing, matching `spec.md` Section 7 and 9 implementation notes.
