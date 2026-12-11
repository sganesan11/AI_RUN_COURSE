# 03-decision.md

## Strategic Decision: Click-&-Collect Availability Intervention

### 1. The Chosen Change
**AI Staleness Timestamp & Confidence-Graded Label (Idea I-01):** We will replace binary "In stock" indicators on the product page with a probabilistic confidence-graded badge coupled with an explicit SAP inventory sync timestamp (e.g., *"Likely in stock — synced 18 mins ago via SAP"*), backed by a 3-tier color coding system (Green, Amber, Red).

### 2. Decision Rationale vs. Runner-Up
* **Why the Chosen Change Won:** It directly addresses the root cause of phantom stock drop-offs (false certainty from binary stock labels) at the earliest possible touchpoint (product page) with low engineering effort (Impact: 5, Effort: 2). It sets honest expectations before the shopper commits time to reserve or travel.
* **Runner-Up Comparison (One-Tap Alternate Store Switcher - Idea I-02):** While I-02 scored high for recovery (Impact: 4, Effort: 2), it acts *after* disappointment occurs. I-01 prevents the initial false expectation, making it a higher-leverage upstream intervention.

### 3. Adversarial Challenge & Safeguard ("What would make this fail?")
* **Challenge:** If SAP sync latency spikes beyond 60 minutes or if customers misinterpret confidence tiers as guaranteed shelf reservations, dissatisfaction will increase.
* **Safeguard:** We introduce a tooltip explaining the confidence score and provide an automated fallback prompt to verify stock with a nearby store if the sync age exceeds 30 minutes.

### 4. Decision Ownership
* **Decision-Owner:** Sarah Chen (Head of CX)
