---
product: Meridian Retail Group OmniChannel Store Platform
feature: AI availability assistant on product detail page
date: 2026-11-28
kata: 2.3
---

### 0. Public Research Synthesis (Omnichannel Retail / Click-&-Collect)
* **Behaviors:** Shoppers blend digital browsing with physical store pickup (BOPIS) to save on delivery fees and bypass long in-store checkout lines. However, when digital inventory misaligns with physical shelf reality ("phantom stock"), shopper behavior fractures into high-friction workarounds (calling stores directly) or immediate churn (switching to competitors). *(Note: Synthesized from retail UX research; benchmarked against NN/g omnichannel principles).*
* **Frustrations:** Discovering out-of-stocks *after* payment or upon arrival at the store counter; receiving abrupt pickup cancellation notices with no explanation or alternative options.
* **Contexts:** Mobile-first browsing during commutes or breaks; high-urgency fulfillment needed immediately after work or before household events.

### 1. Contrasting Behavioral Personas

#### Persona A: "The Time-Constrained Planner" 
* **Goal:** Secure exact items needed for evening schedules without risking a wasted store journey.
* **Urgency, Trust, Risk Tolerance:** High Urgency | Low Trust (distrusts online stock counters due to past phantom stock) | Low Risk Aversion (cannot afford wasted trips).
* **Friction:** Anxiety that reserving online will result in an unannounced cancellation or missing item upon arrival.
* **Current Workaround:** Reserves the item online *and* immediately phones the local store customer service desk to verbally verify physical shelf stock before leaving.

#### Persona B: "The Impulsive Opportunist"
* **Goal:** Capitalize on quick deals or convenient pickup slots while multitasking on mobile.
* **Urgency, Trust, Risk Tolerance:** Low Urgency | High Optimism (trusts that apps work seamlessly) | High Risk Aversion (abandon-and-switch mindset when friction occurs).
* **Friction:** Unexpected out-of-stock messages at checkout or post-reservation cancellation notices that disrupt casual plans.
* **Current Workaround:** Accepts cancellations passively, abandons the cart, and switches immediately to a competing same-day delivery app.

---

### 2. User Journey Map & Satisfaction Scores (Trigger to Outcome)

| Journey Step | Description | Persona A Satisfaction (1-5) | Persona B Satisfaction (1-5) |
| :--- | :--- | :---: | :---: |
| **1. Discovery** | Browsing category/product page and spotting the needed item. | ⭐⭐⭐ (3) | ⭐⭐⭐⭐ (4) |
| **2. Stock Check** | Viewing online inventory indicator before selecting a pickup store. | ⭐ (1 - Distrusts badge) | ⭐⭐⭐ (3 - Unconcerned) |
| **3. Reservation** | Selecting store slot and completing click-&-collect checkout. | ⭐⭐ (2 - Anxious) | ⭐⭐⭐⭐ (4 - Fast & easy) |
| **4. Fulfillment** | Waiting for confirmation email / store picking process. | ⭐ (1 - High dread) | ⭐⭐⭐ (3 - Neutral) |
| **5. Outcome** | Pickup at store counter OR facing phantom stock cancellation. | ⭐ (1 - Wasted trip) | ⭐ (1 - Sudden drop) |

#### Journey Diagram (Mermaid)
```mermaid
journey
    title Click-&-Collect Shopper Journey (Phantom Stock Impact)
    section Discovery
      Browse PDP/Category: 3: Time-Constrained Planner, 4: Impulsive Opportunist
    section Stock Check
      View Inventory Indicator: 1: Time-Constrained Planner, 3: Impulsive Opportunist
    section Reservation
      Select Store & Checkout: 2: Time-Constrained Planner, 4: Impulsive Opportunist
    section Fulfillment
      Waiting for Pick / Confirm: 1: Time-Constrained Planner, 3: Impulsive Opportunist
    section Outcome
      Store Pickup / Cancellation: 1: Time-Constrained Planner, 1: Impulsive Opportunist
```

---

### 3. Top Three Unmet Needs

1. **Verified Real-Time Collectability Assurance:** Users need a trustworthy, predictive indicator of physical shelf reality *before* committing time and payment to a reservation, eliminating phantom stock anxiety.
2. **Proactive Transparency & Instant Fallback:** When inventory anomalies occur during store picking, users need immediate, automated notification and smart substitute suggestions *before* leaving for the store.
3. **Frictionless Cross-Channel Sync:** Users need digital inventory systems that account for live store activity (active carts, pending picks, and foot traffic) without requiring manual phone calls to verify stock.
