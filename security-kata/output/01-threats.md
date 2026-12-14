# 01-threats.md: STRIDE-per-Element Threat List, Meridian Cart & Checkout Service (cart-api)

**Scope:** Elements of `00-dfd.mmd` only. Every threat maps to a named DFD element (E*, P*, DS*, F*).
**Method:** STRIDE-per-Element. External entities get S and R; processes get S, T, R, I, D, E; data stores and flows get T, I, D. Only threats the documented architecture supports are listed; nothing was added to fill a quota.

| Threat ID | DFD Element | STRIDE Category | Threat Description | Attack Scenario | Potential Impact |
|---|---|---|---|---|---|
| T01 | E1: User / External Client | Spoofing | An attacker impersonates a legitimate customer using stolen, guessed or replayed credentials or session tokens. | The attacker replays credentials from another breach (credential stuffing) against the public endpoint behind P1, or reuses a captured session token. | Account takeover: the attacker views the victim's orders and PII and places or alters orders. |
| T02 | E1: User / External Client | Repudiation | A customer denies placing or changing an order, and the system can't prove otherwise. | The customer places an order, then disputes it. cart-api has no attributable record linking the request to an authenticated identity. | Chargebacks and disputed orders with no evidence for the business. |
| T03 | P1: API Gateway / Load Balancer | Denial of Service | Request flooding exhausts gateway capacity and blocks legitimate checkout traffic. | A botnet sends high volumes of HTTPS requests (F1) to the gateway during peak trading. | Checkout is unavailable for all users and sales are lost while the flood lasts. |
| T04 | P2: cart-api Microservice | Spoofing | cart-api trusts identity asserted by the gateway (F2, 'Authenticated API request') without validating it itself. Anything that reaches cart-api directly, or injects identity headers, can act as any user. | An attacker who reaches cart-api from inside TB2, or through a gateway routing or header-forwarding flaw, sends a request with a forged user-identity header. | Impersonation of arbitrary customers: access to their orders and session data. |
| T05 | P2: cart-api Microservice | Tampering | Injection: untrusted request data (F1→F2) reaches Postgres queries (F4) unsanitised and changes order data. | An attacker submits crafted input in a cart or order field that is concatenated into a SQL statement, then reads or modifies other customers' orders. | Mass tampering with order records or theft of them. Integrity and confidentiality of DS1 are lost. |
| T06 | P2: cart-api Microservice | Elevation of Privilege | Broken object-level authorisation: an authenticated customer accesses or modifies another customer's cart or orders by changing an identifier. | A logged-in user changes an order or cart ID in the request; cart-api fetches the record from DS1/DS2 without checking ownership. | Horizontal privilege escalation: disclosure and alteration of other customers' orders and PII. |
| T07 | P2: cart-api Microservice | Information Disclosure | Verbose errors or stack traces in F7/F8 responses reveal internal details, datastore errors or customer data. | An attacker sends malformed requests and harvests stack traces showing schema, hostnames or record fragments, then uses them for follow-on attacks. | Internal details leak, making T05 and T04 easier. Some data may be exposed directly. |
| T08 | P2: cart-api Microservice | Denial of Service | Resource and cost exhaustion: repeatedly triggering the summarise call (F5) uses up DIAL quota and budget and slows cart-api. | An attacker scripts requests that each trigger an LLM summarise call. The DIAL quota runs out, legitimate calls fail and costs spike. | Summarisation is degraded or unavailable, with unplanned AI spend. Checkout may also suffer if the call is on the critical path. |
| T09 | F5: Summarise prompt (cart-api → DIAL LLM) | Information Disclosure | Customer order data and PII included in the summarise prompt leave TB2 for a third-party AI service, where they may be logged, retained or exposed outside the organisation's control. | cart-api builds prompts from DS1 order records (name, address, items) and sends them to DIAL. Provider-side logging or retention, or a misrouted model deployment, exposes them. | Customer PII is disclosed to a third party at scale, a possible GDPR transfer or processing breach, and the organisation loses control of where the data goes. |
| T10 | F6: LLM response (DIAL LLM → cart-api) | Tampering | Prompt injection: untrusted content in the prompt (user-supplied fields such as order notes) steers the LLM, so F6 returns manipulated output that cart-api passes to users or acts on. | An attacker puts instructions in a free-text cart or order field. When it is summarised, the model outputs misleading content, links or script that is rendered to the user (F7/F8). | Misleading or malicious content shown to users (phishing, script injection if rendered unsafely). If cart-api acts on the output, data could be changed. |
| T11 | E2: EPAM DIAL AI Gateway / LLM | Spoofing | cart-api talks to an impersonated LLM endpoint (DNS or configuration tampering, missing TLS verification) that harvests prompts and returns crafted responses. | A misconfigured endpoint URL or DNS hijack sends F5 to an attacker host, which logs the prompts and returns attacker-chosen 'summaries'. | Prompt data (PII) is disclosed and attacker content is injected into responses. |
| T12 | DS1: Postgres Database | Information Disclosure | Unauthorised read access to the customer order database through leaked database credentials, an over-privileged account or an unencrypted backup. | Database credentials leak from cart-api configuration or logs. An attacker with a foothold in TB2 dumps the order tables. | Bulk exposure of all customer orders and PII. |
| T13 | DS1: Postgres Database | Tampering | Unauthorised modification or deletion of order records by an attacker using cart-api's database credentials. | An attacker with stolen cart-api DB credentials changes order statuses, amounts or delivery addresses. | Order integrity is lost, causing fraudulent fulfilment and customer harm. |
| T14 | DS2: Redis Cache | Tampering | Session data in Redis is altered (for example, changing the user bound to a session), leading to session hijack or cart manipulation. | An attacker inside TB2 connects to Redis, which may have no authentication, and rewrites session values so their session maps to another customer. | Session hijack and cart manipulation for affected users. |
| T15 | DS2: Redis Cache | Denial of Service | Memory exhaustion or flushing of Redis evicts active session data and logs users out mid-checkout. | Oversized session payloads, or abuse of an endpoint that writes session data, fill Redis memory and trigger evictions. | Users lose sessions and carts and must log in again. Checkout is temporarily disrupted. |
| T16 | F2: Authenticated API request (P1 → P2) | Information Disclosure | Traffic between the gateway and cart-api inside TB2 is sent unencrypted, exposing tokens and PII to anyone who can sniff the internal network. | An attacker with a foothold in TB2 (a compromised neighbouring workload) captures F2 traffic and extracts session tokens to replay. | Session tokens and customer data exposed, leading to account takeover. |

## Coverage by element

| DFD Element | Threats |
|---|---|
| E1: User / External Client | T01 (S), T02 (R) |
| P1: API Gateway / Load Balancer | T03 (D) |
| P2: cart-api Microservice | T04 (S), T05 (T), T06 (E), T07 (I), T08 (D) |
| F5: Summarise prompt (cart-api → DIAL LLM) | T09 (I) |
| F6: LLM response (DIAL LLM → cart-api) | T10 (T) |
| E2: EPAM DIAL AI Gateway / LLM | T11 (S) |
| DS1: Postgres Database | T12 (I), T13 (T) |
| DS2: Redis Cache | T14 (T), T15 (D) |
| F2: Authenticated API request (P1 → P2) | T16 (I) |

Elements with no listed threat: **F1, F8** (labelled HTTPS in the source, so residual transport risk is low and they are covered at the endpoints by T01 and T03); **F3, F4** (internal datastore flows: their tampering and disclosure risk is covered at DS1/DS2 by T12–T15); **F7** (covered by T07 and T10). Repudiation for P2 is not listed separately because it is the same issue as T02 (no audit trail).

## AI-specific analysis (an LLM is present: E2, EPAM DIAL)

| Concern | Assessment | Threat |
|---|---|---|
| Prompt injection | Applicable if user text reaches the prompt | T10 |
| Sensitive information disclosure | Likely by design: order data sent to a third party | T09 |
| Model or tool misuse / cost abuse | Applicable: metered calls that can be triggered repeatedly | T08 |
| Excessive agency | **Not evidenced.** The DFD shows the LLM returning a response only, with no tools or write actions | (none; re-assess if F6 drives actions) |
| Untrusted retrieved content | The LLM response (F6) is untrusted input to cart-api | T10, T11 |
| Unsafe tool execution | **Not evidenced.** No tool calls are shown | (none) |

**Lethal trifecta check:**

1. Access to private data: **Yes (assumed).** cart-api reads customer orders, and the summarise prompt likely contains them.
2. Exposure to untrusted content: **Possible.** User input (F1) may reach the prompt, and the LLM output (F6) is untrusted.
3. Ability to invoke external tools or actions: **Not evidenced** in the DFD.

**Result: the trifecta is not confirmed (2 of 3 conditions assumed).** This is not a stop condition. If the owner confirms that LLM output can trigger actions (writes to DS1/DS2, outbound calls), all three conditions hold and the design **must go to human security review**.
