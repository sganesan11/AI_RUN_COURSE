---
buyer: Meridian Retail Group
project: Real-Time Predictive Stock Availability
reviews: 02-solution.md
kata_id: 10.W.3
status: Draft adversarial review; fresh-session execution not yet evidenced
---

# 02-review.md — Sceptical Bid-Review Challenge

> **Evidence integrity:** These are three independent-minded critiques prepared from the outline, **not** the output of a separately executed fresh AI session. For kata completion, paste `02-solution.md` into a fresh Claude/ChatGPT/Copilot session with the challenge prompt below, replace or confirm the three critiques with its actual response, and record the date/runtime.

## Challenge prompt for fresh session

> You are a sceptical bid-review director. Attack this solution outline. Name the three sharpest concerns: phase boundaries with hidden scope, governance a sub-vendor could exploit, and assumptions the client could dispute. No praise. Give concrete changes needed before bid approval.

## Three sharpest critiques

| # | Concern | Why it threatens the bid | Required response |
|---|---|---|---|
| **1** | **The 25% cancellation target is not measurable within an undefined pilot window.** | A 50-store rollout may leave too few transactions or too little stable post-launch time to prove causality by Week 12; a buyer could withhold acceptance despite technically working software. | Separate technical acceptance from business-outcome evaluation; freeze baseline, denominator, control/comparison method and minimum sample/window at Phase 1. |
| **2** | **N&N could become an uncontrolled critical path.** | An unverified subcontractor with unspecified access, IP rights, test obligations and remediation timing could delay the Phase-2 integration gate or introduce unreviewed dependencies. | Require approved SOW, access controls, source-code delivery, SBOM, integration tests, escalation SLA and acceptance ownership before Phase 2. |
| **3** | **Phase gates conceal client-dependent latency and data-quality risk.** | POS interface access, 2-second feed freshness and 500-ms inference are promised before real telemetry is tested; delays or inconsistent stores can consume the fixed-price contingency. | Put representative-feed and performance feasibility at Week 2, specify percentile/load definitions and stop/replan rights, and treat missing access as a client dependency. |

## Weakest part selected and patch applied

**Weakest part:** Phase-4 acceptance conflated technical delivery with achieving a 25% cancellation reduction within 12 weeks.

**Before (risk in initial concept):** "Complete pilot and demonstrate 25% fewer cancellations by Week 12" could imply an unconditional outcome warranty without an agreed baseline or sample size.

**Patch applied to `02-solution.md`:**

1. Phase 1 now requires a **signed KPI definition**, cancellation baseline and measurement approach before implementation advances.
2. Phase 4 now requires a **KPI comparison and documented exceptions**, rather than automatic rejection if the business outcome is statistically inconclusive.
3. The phase-gate rule explicitly separates **technical acceptance** (interfaces, performance, security, handover) from the **≥25% business-outcome target**, which depends on transaction volume and the measurement window.
4. The assumptions require Meridian to provide baseline data by Week 2 and agree the measurement method.

**Patch status:** Applied in the delivered `02-solution.md` draft. This is an editorial before/after record, not proof that a fresh-session reviewer independently identified it.

## Fresh-session execution record (complete after running)

- **Review date/time:** [NOT YET RECORDED]
- **AI tool/model:** [NOT YET RECORDED]
- **Actual three critiques (verbatim or faithful excerpts):** [NOT YET RECORDED]
- **Did the reviewer identify the same weakest point?** [NOT YET VERIFIED]
- **Additional change required after actual review:** [NOT YET VERIFIED]
- **Final review verdict:** **PENDING FRESH-SESSION CHALLENGE**
