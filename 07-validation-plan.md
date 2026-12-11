# 07-validation-plan.md

## Task-Based Usability Test Plan: AI Availability Assistant

### Test Objective
Evaluate whether shoppers can successfully interpret the AI confidence-graded availability badge, understand the SAP inventory sync timestamp, and correctly navigate fallback options when stock confidence is low or unverified.

### Participant Profile
* 5 Meridian omnichannel shoppers who have used click-&-collect at least twice in the past 6 months.

---

### Task-Based Usability Questions

* **Task 1 (Happy Path — Product Discovery):**  
  * *Prompt:* "Show me how you'd check whether this item is genuinely collectable at a Meridian store near you today before making a trip."  
  * *Success Criteria:* User locates the availability badge within 5 seconds and correctly interprets the Green confidence indicator.

* **Task 2 (Confidence & Staleness Interpretation):**  
  * *Prompt:* "Look at the availability badge for the downtown store. Show me how you'd find out when this stock status was last updated, and explain what that timestamp means for your trip."  
  * *Success Criteria:* User successfully identifies the SAP sync timestamp and understands the age of the data.

* **Task 3 (Low Confidence / Fallback Path):**  
  * *Prompt:* "Suppose you see an Amber or Red confidence badge on your preferred item. Show me how you'd verify if the item is truly on the shelf without risking a wasted trip."  
  * *Success Criteria:* User notices the warning text/tooltip, understands the stock is unverified, and uses the fallback prompt (e.g., triggering an associate shelf check or checking alternate stores).

* **Task 4 (Alternate Store Selection):**  
  * *Prompt:* "Assume your nearest store is out of stock (Red badge). Show me how you'd find and select a nearby alternative store that has confirmed stock."  
  * *Success Criteria:* User successfully interacts with the store selector or alternate store switcher to locate a Green/Amber store.

* **Task 5 (Discrepancy Reporting / Feedback):**  
  * *Prompt:* "If you arrived at the store and found the item missing despite the online indicator, show me how you'd report this discrepancy to help improve future stock estimates."  
  * *Success Criteria:* User locates and interacts with the discrepancy feedback widget ("Was this accurate? [Yes] [No]") to submit feedback.
