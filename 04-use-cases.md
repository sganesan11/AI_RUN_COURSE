---
case: Case A (Meridian Retail Group)
date: 2026-12-07
---

# AI Use Case Portfolio, Scoring & Commodity Check: Mid-Market EU Omnichannel Retail

## 1. Candidate Use Cases (Generated Against Audited Pains)
1. **Real-Time Predictive Stock Availability (Classical ML):** Uses time-series forecasting and transaction stream analysis to predict inventory stockouts and phantom stock discrepancy probability prior to customer checkout.
2. **Dynamic In-Store Picking & Substitution Recommender (Generative AI):** Generates context-aware, real-time product substitution recommendations for store pickers and shoppers when an item is missing, matching dietary or preference profiles.
3. **Autonomous Omnichannel Inventory Reconciliation Agent (Agentic AI):** An autonomous multi-agent system that continuously reconciles digital OMS inventory records against physical barcode scans, POS data, and CCTV bin counts to eliminate batch-sync latency.
4. **EU Omnibus Compliance & Price Verification Guardrail (Generative AI):** Automatically scans promotional copy, discount claims, and real-time inventory pricing across digital channels to ensure strict adherence to EU Omnibus Directive transparency rules.
5. **Customer Pickup Queue & Notification Orchestrator (Classical ML):** Optimizes store staff dispatch and customer notification queues based on real-time foot traffic and parking lot telemetry to eliminate silent delays.
6. **Automated Support Ticket Triage & Refund Bot (Generative AI):** Parses customer complaint transcripts and app reviews regarding failed click-&-collect orders to instantly issue refunds or store credit, reducing customer service overhead.
7. **Store-Level Micro-Fulfillment Route Optimizer (Classical ML):** Optimizes pick-paths for store associates inside physical retail aisles to reduce order staging time for BOPIS.
8. **Supplier Lead-Time & Stockout Risk Predictor (Classical ML):** Predicts supplier delivery delays and flags potential stock shortfalls weeks in advance using historical supply chain telemetry.
9. **Omnichannel Customer Sentiment Analyzer (Generative AI):** Continuously monitors app store reviews and social channels to extract emerging fulfillment friction points.
10. **Autonomous Multi-Store Stock Balancing Agent (Agentic AI):** Automatically negotiates and initiates stock transfers between nearby regional stores to fulfill high-priority click-&-collect orders before customer cancellation occurs.

---

## 2. Scored Use Case Matrix (Value × Feasibility)

| Use Case ID & Name | Type | Value (1–5) | Feasibility (1–5) | Rationale (Value × Feasibility) |
| :--- | :--- | :---: | :---: | :--- |
| **UC1: Predictive Stock Availability** | Classical ML | **4** | **3** | **Value:** Directly addresses the 7% cancellation pain by warning customers pre-checkout. **Feasibility:** Requires robust POS-to-OMS real-time data pipelines; moderate technical complexity. |
| **UC2: Dynamic Substitution Recommender** | GenAI | **3** | **4** | **Value:** Eases customer pickup friction and reduces cashier desk time. **Feasibility:** Standard LLM API integration with product catalog database; high feasibility. |
| **UC3: Autonomous Inventory Reconciliation Agent** | Agentic AI | **5** | **2** | **Value:** Eliminates the root cause of phantom stock by closing batch-sync latency. **Feasibility:** High complexity across legacy ERP/POS integrations and multi-agent coordination; low initial operational feasibility. |
| **UC4: EU Omnibus Compliance Guardrail** | GenAI | **4** | **4** | **Value:** Mitigates massive regulatory penalties under EU consumer law. **Feasibility:** Straightforward document and marketing copy ingestion pipeline using existing compliance frameworks. |
| **UC5: Pickup Queue & Notification Orchestrator** | Classical ML | **2** | **4** | **Value:** Incremental improvement in pickup wait times, but secondary to the core inventory pain. **Feasibility:** Simple threshold alerting and mobile push notification integration. |
| **UC6: Automated Support Ticket & Refund Bot** | GenAI | **3** | **4** | **Value:** Lowers operational support labor overhead. **Feasibility:** Well-established customer service chatbot architecture. |
| **UC7: Store-Level Pick-Path Optimizer** | Classical ML | **2** | **3** | **Value:** Minor labor efficiency gain inside the store. **Feasibility:** Requires store layout mapping and real-time indoor tracking. |
| **UC8: Supplier Lead-Time Predictor** | Classical ML | **3** | **3** | **Value:** Helps upstream purchasing, but does not solve immediate store shelf discrepancy. **Feasibility:** Standard predictive regression on supplier historical logs. |
| **UC9: Omnichannel Sentiment Analyzer** | GenAI | **2** | **5** | **Value:** Useful diagnostic insights, but does not directly prevent operational stockouts. **Feasibility:** Very high; off-the-shelf NLP sentiment APIs. |
| **UC10: Autonomous Multi-Store Stock Balancer** | Agentic AI | **4** | **2** | **Value:** Greatly reduces regional stockouts by leveraging nearby store inventory. **Feasibility:** Complex cross-store logistics coordination and ERP write permissions. |

---

## 3. Top Three Shortlist
1. **UC3: Autonomous Inventory Reconciliation Agent (Agentic AI)** — Score: 5 × 2 (10) *[Targeted at root cause]*
2. **UC1: Real-Time Predictive Stock Availability (Classical ML)** — Score: 4 × 3 (12) *[Directly mitigates customer cancellation]*
3. **UC4: EU Omnibus Compliance & Price Verification Guardrail (GenAI)** — Score: 4 × 4 (16) *[Directly neutralizes regulatory liability]*

---

## 4. Commodity Check & Final Selection
* **UC4 (EU Omnibus Compliance Guardrail):** **Commodity Check:** *Standard / Commodity.* Multiple compliance software vendors now offer out-of-the-box marketing and pricing audit tools. **Action:** Swapped out to avoid off-the-shelf overlap.
* **Replacement Candidate:** **UC2: Dynamic In-Store Picking & Substitution Recommender (GenAI)** — Score: 3 × 4 (12). *[Non-commodity workflow integration combining real-time customer preference matching with store picker apps].*

### **Final Confirmed Top Three (Non-Commodity):**
1. **Real-Time Predictive Stock Availability (Classical ML)** — Mitigates 7% checkout phantom stock cancellations.
2. **Autonomous Inventory Reconciliation Agent (Agentic AI)** — Solves underlying batch-sync latency between physical shelves and digital storefronts.
3. **Dynamic In-Store Picking & Substitution Recommender (GenAI)** — Custom workflow agent transforming store pick-time exception handling.
