# 02-workshop.md

## Workshop Plan: Click-&-Collect Availability & Phantom Stock Intervention

### 1. Decision & Ownership
* **The One Decision to Close:** Do we display an AI-estimated availability confidence cue and staleness timestamp on the product page, or hide/warn when inventory sync risk is high?
* **Decision-Owner:** Sarah Chen (Head of CX)

### 2. Participants & Roles
* **Sarah Chen** — Head of CX (Decision-Owner)
* **David Park** — Retail Ops
* **Marco Rossi** — Regional GM
* **Engineering Lead** — Technical feasibility & SAP sync integration

### 3. Goals, Tasks & Scope
* **Decide (Core Goal):** Select the UX intervention strategy for resolving "phantom stock" and reducing counter-level cancellation drop-offs.
* **Explore:** Brainstorming proactive alternate store recommendations and real-time confidence scoring mechanisms.
* **Out of Scope:** Pricing adjustments and loyalty rewards program integration.

### 4. Timeboxes (Total: 30 minutes)
* **5m** — Frame (Review journey map drop-off point & Nielsen heuristic findings)
* **15m** — Diverge (HMW generation & ideation sessions)
* **10m** — Converge (Select winning solution path & close decision)

---

## How-Might-We (HMW) Questions (Clustered into 3 Themes)

### Theme 1: Transparency & Inventory Trust (Addressing Binary "In Stock" Illusion)
* *HMW 1:* How might we make the 15–30 minute SAP inventory sync delay visible to shoppers before they make a reservation?
* *HMW 2:* How might we replace absolute binary stock labels ("In stock") with probabilistic confidence indicators?
* *HMW 3:* How might we warn shoppers of phantom stock risk at the exact moment they view the product page?

### Theme 2: Proactive Error Recovery & Friction Reduction (Addressing Counter Drop-offs)
* *HMW 4:* How might we detect missing shelf stock *before* the shopper completes their drive to the store?
* *HMW 5:* How might we guide shoppers to a nearby alternate store instantly when their preferred item is uncollectable?
* *HMW 6:* How might we streamline cancellation and refund notifications to immediately offer alternative re-ordering options?
* *HMW 7:* How might we empower store associates to update local inventory status faster via mobile tools?

### Theme 3: Expectation Management & Pre-Trip Confidence (Addressing Travel Anxiety)
* *HMW 8:* How might we reassure shoppers that their reserved item is physically held and confirmed before they leave home?
* *HMW 9:* How might we provide real-time updates during the fulfillment phase to prevent wasted trips?
* *HMW 10:* How might we set transparent service-level agreements (SLAs) for reservation fulfillment times?

---

## Solution Ideas (3 per Theme)

### Theme 1 Ideas (Transparency & Inventory Trust)
1. **AI Staleness Timestamp:** Display a dynamic badge: *"Stock last synced 18 mins ago via SAP"* on every product page.
2. **Confidence Color-Coding:** Use three tiers (Green: High confidence, Amber: Medium/Stale sync risk, Red: Verify with store) instead of a binary "In stock" label.
3. **Phantom Stock Risk Warning Tool:** Prompt an inline warning when historical cancellation rates for a specific SKU/store combination exceed 5%.

### Theme 2 Ideas (Proactive Error Recovery & Friction Reduction)
1. **Automated Pre-Pickup Audit:** Trigger a rapid associate shelf-check notification 1 hour before scheduled pickup to verify item presence.
2. **One-Tap Alternate Store Switcher:** Instantly display top 3 nearby stores with confirmed stock when an item is flagged as unavailable.
3. **Instant Re-Order Incentive:** Provide a 10% discount voucher embedded directly inside cancellation notifications to offset inconvenience.

### Theme 3 Ideas (Expectation Management & Pre-Trip Confidence)
1. **Hold Confirmation Push Notification:** Send an explicit push notification ("Your item is pulled and bagged") before the customer starts driving.
2. **Store Distance & Travel Advisory:** Display estimated travel time alongside a prompt confirming pickup readiness SLA.
3. **Real-Time Fulfillment Tracker:** Provide a live status progress bar for the reservation (Received -> Sourcing -> Bagged & Ready).
