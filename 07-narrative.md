# 07-narrative.md

## Executive Narrative & Redesign Business Case: AI Availability Assistant

### 1. Executive Summary & Benefit
Meridian Retail Group loses approximately **7% of click-&-collect orders to cancellation at pickup** due to "phantom stock" discrepancies between online inventory and physical shelf reality. This redesign introduces an AI-driven confidence-graded availability badge and real-time SAP sync timestamps on product pages. By setting transparent expectations before shoppers commit time to travel, we protect customer trust, eliminate wasted trips, and drastically reduce pickup cancellation friction.

### 2. Implementation Costs
* **Engineering Cost:** 3 sprints (Frontend badge rendering, SAP inventory sync latency handler, fallback routing logic, and feedback telemetry logging). Estimated at 1.5 FTE backend / 1.5 FTE frontend.
* **Design Cost:** 1 sprint (UI component variants for Green/Amber/Red confidence states, tooltip disclosures, and feedback widget integration). Estimated at 0.5 FTE Product Designer.
* **Content Cost:** 0.25 sprint (Microcopy for confidence tiers, staleness tooltips, fallback messaging, and feedback prompt copy).

### 3. Expected Outcome Metric & Target
* **Metric:** Click-&-collect order cancellation rate at pickup due to phantom stock.
* **Baseline:** 7.0% cancellation rate.
* **Target:** **< 3.0% cancellation rate** within 90 days of rollout across 1,400 stores.
