---
case: Case A (Meridian Retail Group)
date: 2026-12-07
---

# ROI Sketch & Sensitivity Analysis: Real-Time Predictive Stock Availability (Classical ML)

## 1. Cost & Value Drivers Overview
* **Cost Lines:** Initial build (ML engineering & integration), infrastructure/run cost (cloud hosting & inference), change management (store associate training), ongoing monitoring.
* **Value Lines:** Recovered basket revenue from avoided click-&-collect cancellations, reduced customer support overhead (tier-1 refund/complaint handling).

---

## 2. Scenario Modelling (Pessimistic / Base / Optimistic)

| Cost / Value Line | Pessimistic Range | Base Range | Optimistic Range | Source Benchmark / Verification Status |
| :--- | :--- | :--- | :--- | :--- |
| **Initial Build Cost** | €180,000 | €150,000 | €120,000 | *Unverified — EPAM Data Practice Benchmark (Confirm before exec review)* |
| **Run Cost / Inference (Annual)** | €45,000 | €35,000 | €25,000 | *Unverified — Cloud AI Inference Benchmark, Q3 2025 (Confirm before exec review)* |
| **Change Mgmt & Monitoring (Annual)** | €30,000 | €20,000 | €15,000 | *Unverified — Retail Change Mgmt Estimator (Confirm before exec review)* |
| **Recovered Basket Revenue (Annual)** | €800,000 | €1,800,000 | €3,200,000 | *Sourced — Meridian Retail Baseline & Deloitte Retail Outlook Q3 2025* |
| **Support Overhead Saved (Annual)** | €50,000 | €90,000 | €150,000 | *Unverified — Meridian Customer Operations Log (Confirm before exec review)* |
| **Net Annual Value (Value minus Run Cost)** | €775,000 | €1,835,000 | €3,310,000 | *Calculated* |
| **Payback Period** | **3.1 Months** | **1.1 Months** | **0.5 Months** | *Calculated (Months until cumulative net value > initial build cost)* |

---

## 3. Top Two Sensitivity Drivers
To identify the core drivers of this ROI model, variables were flexed by ±20%:
1. **Driver 1: Recovered Basket Revenue (Adoption × Basket Size × Cancellation Reduction Rate)**
   * *Sensitivity Impact:* **High.** A 20% drop in recovered revenue (€1.44M base) extends the pessimistic payback period to nearly 4 months, whereas a 20% increase drops payback to under 1 month. This is our primary value driver.
2. **Driver 2: Initial Build Cost (ML Engineering & Integration Complexity)**
   * *Sensitivity Impact:* **Moderate.** Varying build costs by ±€30k shifts the payback window by approximately 0.2 to 0.4 months across scenarios, making implementation efficiency important but secondary to top-line capture.
