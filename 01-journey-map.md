# 01-journey-map.md

## Click-&-Collect Customer Journey Map (Current State)

| Phase | Step / Action | Emotion | Frustrations (up to 3) | Drop-off? |
|---|---|---|---|---|
| **1. Search & Discovery** | 1. Search item online | Neutral 😐 | 1. Unclear stock filters<br>2. Generic availability indicators | No |
| **2. Product & Reservation** | 2. Product page shows “In stock” | Optimistic 🙂 | 1. False sense of security (unaware of "phantom stock")<br>2. No visibility into inventory sync timestamp | No |
| **3. Reservation** | 3. Reserve for store pickup | Confident 😊 | 1. Friction in selecting store location<br>2. Lack of confirmation SLA | No |
| **4. Fulfillment & Travel** | 4. Drive to store & arrive | Anticipatory 😌 | 1. Travel time and effort expended<br>2. Anxiety regarding whether reservation was processed | No |
| **5. In-Store Pickup** | 5. Associate checks shelf / item missing | Frustrated 😠 / Angry 😡 | 1. Wasted trip discovered only at the counter<br>2. Inefficient communication from store associate<br>3. Discrepancy between online "In stock" claim and physical reality | **Yes (Primary Drop-off / Failure Point)** |
| **6. Resolution** | 6. Cancellation + refund offered | Disappointed 😞 | 1. Time wasted re-shopping<br>2. Inconvenience of refund processing lag | No |

---

## Mermaid Journey Visual (Optional)

```mermaid
journey
    title Click-&-Collect Current Journey (Meridian Retail)
    section Search & Discovery
      Search item online: 3: Neutral
    section Product & Reservation
      Product page shows "In stock": 4: Optimistic
      Reserve for store pickup: 4: Confident
    section Fulfillment & Travel
      Drive to store & arrive: 3: Anticipatory
    section In-Store Pickup
      Associate checks shelf / item missing: 1: Angry
    section Resolution
      Cancellation + refund offered: 2: Disappointed
```
