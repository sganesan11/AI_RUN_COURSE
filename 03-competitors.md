---
product: Meridian Retail Group OmniChannel Store Platform
feature: AI availability assistant on product detail page
date: 2026-11-28
kata: 2.4
---

### 1. Competitive Landscape Comparison Table

| Product / Competitor | Approach (How it solves the user job) | Strength | Weakness | Differentiator Dimension |
| :--- | :--- | :--- | :--- | :--- |
| **1. Walmart App (BOPIS)** | Leverages massive store footprint and predictive supply-chain algorithms to estimate store stock and manage curbside pickup slots. | Extremely fast curbside check-in via geofencing; high fulfillment scale. | Black-box inventory indicators; often fails to reflect mis-shelved or phantom stock until fulfillment picking. | Relies on raw scale rather than real-time store-level shelf probability. |
| **2. Target App (Drive Up)** | Integrates store-as-hub fulfillment with an internal ML Inventory Ledger to track fast-moving stock and streamline pickup. | Highly reliable app UX; clear pre-checkout warnings when stock is low in specific zones. | Limited transparency on *why* an item is flagged low; reactive substitution flows rather than proactive prevention. | Focuses on inventory tracking after checkout rather than predictive collectability *before* reservation. |
| **3. Amazon (Local / Rufus)** | Uses centralized AI demand-forecasting and conversational assistants (Rufus) to verify cross-channel and local locker/hub availability. | Unrivaled conversational product discovery and vast product data coverage. | Disconnected from traditional physical retail store shelves; click-&-collect is fragmented across third-party hubs. | Treats physical retail as secondary to shipping logistics and central lockers. |
| **4. Meridian Retail Group (Us)** | Embeds an AI availability assistant directly on the product detail page that predicts shelf collectability before reservation. | Proactive confidence scoring combining SAP sync with real-time store pick signals; prevents phantom stock before checkout. | Brand-new capability requiring initial calibration across pilot store networks. | **Predict shelf collectability dynamically, with a visible confidence badge and automated fallback states.** |

---

### 2. Core Differentiator
* **Verb + Specific Dimension:** **"Predict shelf collectability dynamically, with a visible confidence badge and automated fallback states."** Rather than blindly displaying static stock counts that lead to phantom stock, Meridian's assistant explicitly calculates real-time shelf recovery probability *before* the shopper reserves the item.

---

### 3. Lifted AI Capability (Carried Forward)
* **Named AI Capability:** **Predictive Collectability Confidence Scoring with Latency-Safe Fallback.** 
* **Justification:** Lifted and adapted from advanced predictive inventory sync patterns observed in modern retail leaders (such as Walmart and Target's ML ledgers), this AI capability computes real-time stock probability (combining SAP ERP data with active store pick signals) and displays a transparent confidence badge (<500ms latency), ensuring zero-surprise click-&-collect reservations. This capability carries directly forward into our PRD and the Deep series.
