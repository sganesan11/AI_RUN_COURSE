# 04-ai-ac.md

## User Story & AI Acceptance Criteria: AI Staleness Timestamp & Confidence-Graded Label

### User Story
**As a** click-&-collect shopper preparing to make a trip to a Meridian retail store,  
**I want** to see a confidence-graded availability badge and a recent sync timestamp on the product page,  
**So that** I can assess whether the item is genuinely collectable before I commit time to travel, avoiding wasted trips caused by phantom stock.

---

### Base Acceptance Criteria
* **AC1.** WHEN a product has store stock data, THEN the product page shows an availability indicator per nearby store.
* **AC2.** WHEN no store within range has the item, THEN show "Not collectable nearby" + a delivery option.
* **AC3.** WHEN stock data is missing for a store, THEN omit that store (don't guess).
* **AC4.** WHEN the user taps a store, THEN show last-confirmed time + distance.

---

### AI-Specific Acceptance Criteria (AI-AC)

* **AI-AC1 (Confidence):**  
  WHEN the AI estimates store availability, THEN the product page MUST display a 3-tier confidence badge (Green for >90% confidence, Amber for 70–90%, Red for <70%) calculated from inventory turnover, recent sales velocity, and SAP sync age.

* **AI-AC2 (Refusal / Fallback):**  
  WHEN SAP inventory sync latency exceeds 60 minutes or confidence drops below 50%, THEN the system MUST suppress the absolute stock claim and fallback to displaying *"Stock status unverified — please call store to confirm"* with an option to trigger an instant associate shelf check.

* **AI-AC3 (Latency):**  
  WHEN a user loads the product page with location enabled, THEN the AI availability estimation and badge rendering MUST complete within $\le 500\text{ ms}$ of page render.

* **AI-AC4 (Disclosure):**  
  WHEN the availability badge is displayed, THEN the UI MUST include an explicit info tooltip or disclosure text stating: *"Availability is estimated by AI using inventory metadata and recent store signals; real-time shelf stock may vary."*

* **AI-AC5 (Feedback):**  
  WHEN a user taps the availability badge, THEN the UI MUST provide a lightweight feedback mechanism (*"Was this accurate?"* with Yes/No buttons) to log user discrepancy reports and retrain the availability model.

* **AI-AC6 (Negative AC):**  
  WHEN an item's inventory data indicates zero physical stock or unconfirmed sync status, THEN the AI MUST NOT display a Green ("High Confidence / In Stock") badge or allow 1-click pickup reservation without an explicit warning prompt.
