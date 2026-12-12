# K 5.W.9 - By-hand vs by-agent comparison

## What both produced
- Both methods successfully produced a fully functioning Tiny Log Summary CLI (`src/logsum.py`) matching `spec.md`.
- Both generated a comprehensive pytest test suite (`tests/test_logsum.py`) covering edge cases like missing levels, malformed timestamps, and empty input files.
- Both configured a working GitHub Actions CI workflow (`.github/workflows/ci.yml`) enforcing `ruff` linting and `pytest` execution.
- Both produced documentation artefacts including test notes, CI notes, refactor notes, questions/verification reports, and PR provenance notes.

## Where the agent saved time
- **Boilerplate Generation:** The agent rapidly generated repetitive test scaffolding, CI YAML syntax, and documentation templates in seconds rather than minutes.
- **Linter Rule Formatting:** The agent immediately structured imports and code to satisfy `ruff` rules (such as `import datetime.UTC` and import sorting `I001`) without manual trial and error.
- **Multi-File Context Management:** The agent simultaneously updated `spec.md`, `src/logsum.py`, and `tests/test_logsum.py` for features like `--min-count N` without missing cross-file references.

## Where the agent went wrong or shorter
- **Subprocess CLI Invocation Mismatch:** Initially, the agent wrote tests invoking `logsum.py` as a module (`-m logsum.cli`), which failed because it is a standalone script executed via positional arguments (`python src/logsum.py input output`).
- **Path Resolution Blind Spots:** The agent assumed flat test execution paths, requiring dynamic script path resolution (`Path(__file__).resolve().parent.parent / "src" / "logsum.py"`) to prevent `FileNotFoundError` during `pytest` runs across different directory structures.
- **Implicit Assumptions:** The agent occasionally omitted edge case validation comments or truncated refactor rationales unless explicitly prompted by strict step-by-step gates.

## What the agent did better
- **Completeness & Determinism:** The agent consistently produced syntactically valid Python standard-library code with robust exception handling (`try/except` blocks for file I/O and ISO timestamp parsing) without typos.
- **Exhaustive Edge-Case Coverage:** The agent generated all 8 required unit test cases on the first attempt, covering composite key grouping, missing levels, and malformed timestamps cleanly.
- **Traceability:** When prompted, the agent strictly adhered to provenance and audit trail requirements (`provenance-note.md`), detailing exact files changed and context loaded.

## What I learned about supervised vs async
- **Supervised Incrementalism vs. Async Drift:** In the supervised step-by-step chain (K 5.W.1–8), catching and correcting path errors (`PYTHONPATH`, positional vs. flag arguments) taught deep understanding of CLI execution mechanics. In contrast, async agent execution requires airtight planning and explicit constraints, or small integration bugs (like incorrect module execution flags) will slip through until tests run.
- **The Value of Gates:** Automated gates (`ruff check .` and `pytest -v`) are non-negotiable when delegating to an agent. Without them, async outputs remain untested black boxes.

## What I would do differently next time
- **Enforce Strict Interface Contracts Early:** Before letting the agent write tests or implementation, explicitly specify the exact CLI invocation signature (`python src/logsum.py [input] [output]`) in the prompt to prevent module vs. script execution mismatches.
- **Incremental Plan Approval:** Break down multi-file async tasks into smaller, isolated verification loops (spec $\rightarrow$ implementation $\rightarrow$ tests $\rightarrow$ CI) rather than requesting a single all-in-one replay pass.
