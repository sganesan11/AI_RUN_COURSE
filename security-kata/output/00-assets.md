# 00-assets.md: Asset Inventory, Meridian Cart & Checkout Service (cart-api)

**Scope:** The elements in `00-dfd.mmd` (from `../00-dfd.mmd`). Store Associate / POS is out of scope.
**Sensitivity scale:** Public, Internal, Confidential, Restricted.
**Note:** The source DFD names components and flows only. It does not describe authentication, encryption, key management or data fields. Anything inferred is marked *(assumption)*.

| Asset ID | Asset Name | Description | Sensitivity | System Component | Trust Boundary |
|---|---|---|---|---|---|
| A01 | Customer credentials and session tokens | Whatever authenticates the user on F1/F2 and is stored as session data in DS2. The mechanism isn't specified *(assumption: a bearer token or session cookie)*. | Restricted | E1, F1, P1, F2, P2, DS2 | Crosses TB1 into TB2 |
| A02 | Session data / cart state | Session data read and written by cart-api (F3). | Confidential | DS2, F3 | TB2 |
| A03 | Customer orders | Order records read and written by cart-api (F4). Assumed to include customer PII such as name, contact details and delivery address *(assumption)*. Becomes **Restricted** if payment data is stored, which the source doesn't say. | Confidential | DS1, F4 | TB2 |
| A04 | Summarise prompt payload | The prompt cart-api sends to the DIAL LLM (F5). The source doesn't say what it contains; it is assumed to include order or session content *(assumption)*. | Confidential | P2, F5, E2 | Leaves TB2 for a third party |
| A05 | LLM response | The model output returned to cart-api (F6) and possibly passed on to the user (F7/F8). It is untrusted input. | Internal | E2, F6, P2, F7, F8 | Enters TB2 from outside |
| A06 | EPAM DIAL API credential | The credential cart-api presumably uses to call DIAL (F5) *(assumption: the DFD shows an API call but no auth details)*. | Restricted | P2 | TB2 |
| A07 | Datastore credentials | The credentials cart-api presumably uses for Postgres and Redis *(assumption)*. | Restricted | P2, DS1, DS2 | TB2 |
| A08 | Gateway routing and authentication configuration | The rules P1 uses to authenticate and forward requests to cart-api (F2 is labelled "Authenticated"). | Internal | P1 | TB1 |

## Open questions for the system owner

1. How does F1/F2 authenticate users? Does cart-api re-validate identity, or does it trust the gateway?
2. Exactly which fields go into the summarise prompt (F5)? Does it include PII?
3. Is the LLM response (F6) only displayed, or does cart-api act on it (for example, writes to DS1/DS2)?
4. Are F2–F4 encrypted inside TB2? Are DS1 and DS2 encrypted at rest and protected by authentication?
5. Where is the DIAL credential stored, and how is it rotated?
