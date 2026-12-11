# 00-discovery-context.md

## Architectural Context — Meridian Retail Group (Case A)

### 1. Business Layer
* **Revenue & Scale:** Omnichannel retailer operating 1,400 stores across 22 countries with annual revenues in the mid-market €1–5B band.
* **Market Pressure:** Operating in DACH and Benelux under strict margin compression, balancing value-driven consumer caution against rising last-mile fulfillment and click-&-collect operational costs.
* **Key Stakeholders:** Sarah Chen (Head of CX), David Park (Retail Ops), Marco Rossi (Regional GM), store associates, and omnichannel shoppers.
* **Success Measure:** 15% relative reduction in click-&-collect pickup cancellations within 30 days of release (reducing baseline cancellations from ~7% to $\le 3\%$).

### 2. Product Layer
* **Customer-Facing Surfaces:** Responsive web and mobile app product detail pages (PDP), store picker widget, and reservation confirmation screens.
* **Channels:** Omnichannel unified commerce (web, mobile app, and physical pickup counters).
* **User Moments:** Searching for an item online, checking nearby store availability before committing to a trip, reserving for click-&-collect, arriving at the pickup counter, and managing order fulfillment or cancellation.

### 3. Engineering Layer
* **Target Tech Stack:** Cloud-native architecture deployed on AWS (EKS), integrating with modern e-commerce frontends.
* **Legacy Systems Coexisting:** SAP ECC backend inventory sync operating with a 15–30 minute batch latency; legacy regional commerce stacks across 22 countries.
* **Integration Patterns:** Asynchronous inventory synchronization feeds via SAP; AI availability assistant microservice communicating via secure REST APIs with non-PII telemetry payload rules.

### 4. Regulatory Layer
* **GDPR & CCPA:** Applies to any personalized touchpoints; customer identity and personal purchase history are strictly excluded from the AI availability prediction telemetry path.
* **EU AI Act:** Customer-facing AI transparency requirements apply; high-risk classification requires formal audit confirmation.
* **EU Omnibus Directive:** Enforces strict accuracy and transparency on digital trading availability claims, penalizing misleading stock or pricing status (directly relevant to eliminating phantom stock).
* **PSD2 SCA:** Strong Customer Authentication protocols apply to payment and checkout paths where applicable.

---

### Five Implicit Architecturally Significant Assumptions

1. **Assumption:** *SAP inventory sync latency (15–30 minutes) can serve real-time omnichannel availability queries.*
   * **Hint in Brief:** "SAP inventory sync is 15–30 min, so stock can be stale."
   * **What Breaks:** If treated as real-time absolute truth without staleness timestamps or confidence scoring, shoppers will continue experiencing phantom stock discrepancies and store pickup cancellations.

2. **Assumption:** *Customer PII and order history can be cleanly decoupled from inventory inference models.*
   * **Hint in Brief:** "Data: non-PII stock and store metadata go to the AI; customer identity and order history stay out of the AI path."
   * **What Breaks:** If user session data or purchase history inadvertently leaks into the AI model inputs during feature expansion, the system instantly violates GDPR/CCPA compliance boundaries.

3. **Assumption:** *Store associates will maintain reliable local physical inventory signals that align with system availability.*
   * **Hint in Brief:** "Using the SAP inventory sync and store-level signals..."
   * **What Breaks:** If store-level pick signals or shelf audits are neglected or performed inconsistently by staff across 1,400 stores, the AI's confidence scoring model will degrade and produce false positives.

4. **Assumption:** *Shoppers will correctly interpret probabilistic confidence indicators rather than demanding 100% stock guarantees.*
   * **Hint in Brief:** Proposed feature "estimates whether an item is really collectable... so the shopper avoids a wasted trip."
   * **What Breaks:** If UI microcopy fails to clearly communicate confidence levels and sync staleness, users will blame the digital platform for lost items, eroding trust in automated recommendations.

5. **Assumption:** *The AWS EKS infrastructure can sustain low-latency AI inference (<500ms) without overwhelming legacy SAP read capacity.*
   * **Hint in Brief:** Integrating an AI availability assistant on the product page across high-traffic omnichannel storefronts.
   * **What Breaks:** Uncached real-time AI inference queries hitting legacy SAP sync stores concurrently during peak retail hours can cause backend connection exhaustion or severe page load latency degradation.
