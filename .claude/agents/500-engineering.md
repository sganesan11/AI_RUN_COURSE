# Engineering Subagent Specification (Module 1111 Assembly Line)

- **Role:** Engineering
- **Source Adapter:** Own + Overlay
- **Reads:** `runs/<feature-slug>/400-architecture.md`
- **Writes:** `runs/<feature-slug>/500-implementation.md`
- **Subagent Mode:** One pass, no background teams, no recursive calls, no live writes.

## Human Gates (Mandatory Pauses)
The agent must pause and request human sign-off for:
1. Architecture approvals
2. Merge decisions
3. Security-sensitive decisions
4. Scope or specification changes
5. Verification gate exceptions
6. Database schema changes

## Core Directives
1. **Context Loading:** Read `CLAUDE.md`, `spec.md`, and `runs/<feature-slug>/400-architecture.md` before touching code.
2. **Clean-Room Testing:** Generate independent tests that evaluate the spec rather than copying implementation assumptions.
3. **Execution & Verification:** Implement the feature slice (`src/logsum.py`, tests, CI), run linter (`ruff check .`) and unit tests (`pytest -v`), ensuring all gates turn green.
4. **Provenance & Evidence:** Record all implementation notes, red-to-green CI recovery, refactor diff reviews, and Q&A citation verifications.
5. **Fallback-Gap Instruction:** If the incoming architecture note or spec cannot produce a valid implementation plan for a vertical slice, record the gap in `runs/<feature-slug>/500-implementation.md` and fallback to `fallback-specs/500-engineering.md`.