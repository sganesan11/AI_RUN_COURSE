---
product: Meridian Retail Group OmniChannel Store Platform
feature: AI availability assistant on product detail page
date: 2026-11-28
kata: 2.7
---

# Traceability Matrix: Stories to Outcome Metric

## 1. Core Outcome Metric
* **Metric ID:** M-01
* **Metric Definition:** Reduction in click-&-collect pickup order cancellations due to stock discrepancies from **7% to ≤2%** within **30 days post-launch** across pilot stores.

## 2. Story-to-Outcome Traceability Table

| Story ID | Story Title | RICE Rank | Connects to Metric M-01? | Traceability Rationale / Mechanism |
| :--- | :--- | :---: | :---: | :--- |
| **US-01** | Real-Time Collectability Confidence Badge | #1 (Rank 1) | **Yes** | Direct driver: provides pre-reservation confidence so users do not reserve phantom stock. |
| **US-02** | Store Selection & Location Binding | #2 (Rank 2) | **Yes** | Foundational prerequisite: ensures inventory accuracy calculations map to the correct physical store. |
| **US-03** | Inventory Data Sync Delay & Fallback State | #3 (Rank 3) | **Yes** | Risk mitigator: prevents false-positive reservations during data lag, reducing mismatch cancellations. |
| **US-09** | Clear Visual Indicators for Stock Status | #4 (Rank 4) | **Yes** | Usability driver: ensures shoppers correctly interpret confidence badges before committing. |
| **US-07** | System Latency <500ms Performance NFR | #5 (Rank 5) | **Yes** | Adoption driver: prevents latency drop-offs, ensuring users actually view availability data before checkout. |
| **US-05** | Ingest Live Store Picking Signals | #6 (Rank 6) | **Yes** | Backend accuracy driver: feeds real-time physical shelf reality into AI predictions. |
| **US-04** | Proactive Substitute Suggestions | #7 (Rank 7) | **Yes** | Recovery driver: prevents pickup cancellation by securing accepted substitutes mid-fulfillment. |
| **US-06** | Store Associate Low-Confidence Pick Flags | #8 (Rank 8) | **Yes** | Operational driver: alerts staff to verify shelf stock before customer arrival. |

## 3. Matrix Audit & Validation
* **Orphaned Stories (Stories with no metric):** None (0 stories). All active backlog items trace directly to metric M-01 or supporting operational reliability.
* **Unlinked Metrics (Metrics with no stories):** None (0 metrics). Metric M-01 is fully backed by stories US-01 through US-07.
