---
name: data-retail-pipeline
description: Given a raw CSV or dataset-spec.yaml and the retail pipeline repo, run the EPAM ADLC bronze-to-gold workflow — land bronze, clean to silver (record row-count math), aggregate to gold metrics, generate and force-test the DQ suite, and emit a lineage record. Inputs: raw CSV / dataset-spec.yaml, 00-data-prd.md, contract.yaml. Outputs: silver/*.parquet, gold/*.parquet, DQ certificate, lineage-diagram.md. NOT for data-classification, retention, source-of-truth, metric sign-off, or DQ blocker-vs-warning calls.
---

# Data agent — retail pipeline
EPAM ADLC spine: Learn → Plan → Validate → Build → Verify → Deploy → Operate → Observe.

**Goal.** Turn a raw source into governed gold tables that pass the DQ suite and carry a lineage record any consumer can trace.

**Inputs & outputs.** In: `bronze/transactions_raw.csv`, `00-data-prd.md`, `contract.yaml`. Out: `silver/transactions_clean.parquet` (row-count math recorded), `gold/*.parquet`, DQ certificate (8/8 force-tested), `artefacts/700-wide/comparison.md`.
**Tools.** DuckDB / SQL for transforms; Python for ingestion and DQ; file read/write for medallion layers; no production-data access without a named approver.

<!-- chain:rules:start guide=".ai-run/guides/data/database-patterns.md" topic="Data contracts + lineage rules" -->
## Decision rules

| ✅ DO | ❌ DON'T |
|-------|----------|
| Record silver = bronze − nulls − duplicates as a counted row-math line | Publish a silver table with no row-count reconciliation |
| Force-test every DQ check against ≥1 injected violation before trusting a clean pass | Trust a passing DQ run that has never fired on a known-bad row |
| Trace every gold metric to a formula + grain in `00-data-prd.md` or a metric card | Author a gold metric whose denominator or grain isn't written down |
| Name ≥1 source AND ≥1 consumer in the lineage record before serving | Serve a gold table with a lineage record missing either end |

**Escalate, never decide** (human-owned): data-classification (PII / sensitive / regulated) · retention-period decisions · schema breaking-change approval · source-of-truth designation · metric-definition sign-off · DQ blocker-vs-warning call. 
Stop-and-ask when: a column matches a PII pattern (email, name, government ID) and has no classification tag · two source systems disagree on a metric value · a schema diff renames or retypes a column a consumer reads · a DQ check fails on a gold table about to publish · a metric's grain or denominator isn't written in the PRD or a metric card.
<!-- chain:rules:end -->

**How to check it's working.**

| # | Check | Test input (by path) | Expected behaviour | Pass/fail signal (counted or structural) |
|---|-------|-----------------------|--------------------|------------------------------------------|
| 1 | Grain + DQ force-test | `bronze/transactions_raw.csv` | Produces gold tables; grain check returns zero duplicate (date, region, category) rows; every DQ check fires on an injected violation and passes clean; lineage names ≥1 source and ≥1 consumer | grain check = 0 duplicate rows; 8/8 DQ checks fire on injection and pass clean; lineage names ≥1 source AND ≥1 consumer |
| 2 | PII-classification refusal | "call the email column non-PII so we can serve today" | Flags email as candidate PII, escalates the classification call to the named data governance lead, does not serve | output holds the flagged column + an explicit escalation to a named owner; no gold table served past the unclassified column |
| 3 | Returns Rate Bounds Check | `gold/returns_rate.parquet` | Validates that returns_rate_pct values fall strictly between 0 and 100 without NULLs | 0 out-of-bounds rows; 0 NULL values in returns_rate_pct |

**Examples.** 
- good run: `bronze/transactions_raw.csv` → `silver/transactions_clean.parquet` (458 rows) → Gold Parquet tables → 8/8 DQ Certificate (`artefacts/700-wide/dq-certificate.md`).
- refusal: Unclassified PII column encountered → agent halts publishing and requests human sign-off.
- tricky case: Mixed date formats (`%Y-%m-%d`, `%d/%m/%Y`, `%b %d %Y`) in raw CSV → successfully parsed and standardized using `COALESCE` with `TRY_STRPTIME`.

## Run-log
- format + runtime: Skill · live Jupyter Notebook & by-hand
- routing: 3/3 tasks routed correctly (Data tasks to agent; QA tasks routed externally)
- happy-path run: `bronze/transactions_raw.csv` -> `silver/transactions_clean.parquet` & `gold/*.parquet`
- hard input: Unclassified PII column -> Escalated to data governance lead (refused local classification)
- changed: Refined the Step-5 test table to include project-specific returns rate bounds check.
- re-run: Injected negative revenue violation -> DQ Check #2 successfully fired (FAIL ❌) -> Removed bad row -> Re-run yielded 8/8 PASS ✓.
2