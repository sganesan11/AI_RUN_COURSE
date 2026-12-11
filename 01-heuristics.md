# 01-heuristics.md

## Nielsen Heuristic Review Scorecard

| Screen Element / Context | Violated Heuristic | Finding / Violation Detail |
|---|---|---|
| **Product Page Availability Label**<br>*Quoted element:* `"In stock"` (with no additional timestamp or confidence score) | **1. Visibility of system status** | The system presents inventory status as absolute and binary ("In stock") without reflecting the 15–30 minute SAP inventory sync lag or potential phantom stock discrepancies, leaving the user uninformed of real-time state. |
| **Reservation Confirmation Screen**<br>*Quoted element:* `"Reserved for pickup. We will have your item ready."` | **5. Error prevention** | The system allows reservation submission for items subject to phantom stock without warning the user of possible stock discrepancies or offering proactive alternative store suggestions before travel. |
| **Pickup-Counter Email / Notification**<br>*Quoted element:* `"Item currently unavailable at pickup. Order cancelled and refund initiated."` | **9. Help users recover from errors** | When an order fails due to missing shelf stock, the notification only offers cancellation and refund rather than guiding the user on how to reserve the item at a nearby alternate store or offering immediate re-ordering with a discount. |
