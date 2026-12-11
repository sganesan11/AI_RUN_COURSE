# 00-jtbd-feasibility.md

## Jobs-To-Be-Done (JTBD) Statement

**When** I am checking online stock for a click-&-collect order before making a trip to a Meridian retail store,  
**I want** to know the realistic, near-real-time availability of the item at my nearby store accounting for inventory discrepancies ("phantom stock"),  
**So I can** avoid a wasted trip caused by stale stock syncs and be confident the item is actually collectable when I arrive.

---

## Two-Branch AI Feasibility Checklist & Verdicts

### Branch 1 — AI IN THE PROCESS (Using AI to design/deliver)
| Checklist Item | Verdict | Rationale |
|---|---|---|
| Client permits AI tools for delivery? | **Yes** | Meridian approves EPAM CodeMie and permitted third-party AI tools with anonymized inputs. |
| Sensitive data kept out of AI inputs? | **Sensitive Data Guarded / Conditional** | Customer identity and order history are strictly kept out of the AI path; only non-PII stock and store metadata are processed. |
| Approved toolset named? | **Yes** | EPAM CodeMie, Claude, ChatGPT, and Gemini (with anonymized inputs). |

**Branch 1 Overall Verdict: Conditional (C)**  
*Rationale:* Permitted under strict data governance ensuring non-PII operational boundaries are maintained.

---

### Branch 2 — AI IN THE PRODUCT (The availability assistant itself)
| Checklist Item | Verdict | Rationale |
|---|---|---|
| Stock data ready and fresh enough for the promise we'd make? | **Conditional** | SAP sync latency is currently 15–30 minutes, creating a window for stock staleness that requires clear expectation management on the UI. |
| Regulatory framework clear (GDPR/CCPA; AI Act class)? | **Conditional** | GDPR/CCPA apply to any personalized touchpoints, and the EU AI Act high-risk classification remains unconfirmed and requires audit. |
| Worst case understood: who is harmed if the estimate is wrong? | **Yes** | The worst case is a wasted trip for the shopper (customer friction and frustration), which is bounded since no PII or critical financial/health safety is impacted. |

**Branch 2 Overall Verdict: Conditional (C)**  
*Rationale:* Feasible provided that UI messaging accounts for the 15–30 min inventory sync staleness and regulatory compliance is verified.

---

## Approved Toolset for the Rest of the Series

1. **Primary Coding & Delivery Assistant:** EPAM CodeMie (pre-approved enterprise tool).
2. **Supplemental AI Critique & Delivery Tools:** Claude, ChatGPT, Gemini (strictly requiring anonymized inputs with zero PII).
3. **Documentation & Analysis Tools:** Markdown editor and DIAL workspace tools.
