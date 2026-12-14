# 01-threats.md — STRIDE Threat List (Meridian Click & Collect)

| Element | Category | Threat | Notes |
|---|---|---|---|
| **Customer (External Entity)** | Spoofing (S) | An attacker hijacks an expired customer session token on a shared device to impersonate a legitimate user during checkout. | External Entity: S + R |
| **Customer (External Entity)** | Repudiation (R) | A customer denies having authorized a click & collect purchase, exploiting the lack of multi-factor authentication on guest orders. | External Entity: S + R |
| **Store Associate (External Entity)** | Spoofing (S) | A terminated store employee reuses their dormant badge credentials to access the POS terminal and approve fraudulent pickups. | External Entity: S + R |
| **Store Associate (External Entity)** | Repudiation (R) | A store clerk denies having handed over high-value merchandise, claiming the QR scan was executed by an automated script. | External Entity: S + R |
| **Cart & Checkout Service (Process)** | Spoofing (S) | An attacker crafts a forged JWT claiming administrative privileges to bypass cart validation rules. | Process: S + T + R + I + D + E |
| **Cart & Checkout Service (Process)** | Tampering (T) | An attacker injects malicious SQL into the cart discount code field, altering order totals before persistence. | Process: S + T + R + I + D + E |
| **Cart & Checkout Service (Process)** | Repudiation (R) | The service deletes error-level audit logs following a failed transaction, removing trace evidence of fraudulent checkouts. | Process: S + T + R + I + D + E |
| **Cart & Checkout Service (Process)** | Information Disclosure (I) | Unmasked customer PII (credit card digits and home addresses) is leaked in verbose API debugging responses. | Process: S + T + R + I + D + E |
| **Cart & Checkout Service (Process)** | Denial of Service (D) | An automated botnet floods the cart reservation endpoint with millions of dummy requests, exhausting server memory. | Process: S + T + R + I + D + E |
| **Cart & Checkout Service (Process)** | Elevation of Privilege (E) | An unauthenticated external user invokes internal debugging administrative endpoints exposed on the public API gateway. | Process: S + T + R + I + D + E |
| **Customer Cart State (Data Store)** | Tampering (T) | An attacker modifies Redis session key values directly via an SSRF vulnerability, inflating item quantities without payment. | Data Store: T + I + D |
| **Customer Cart State (Data Store)** | Information Disclosure (I) | Unencrypted cache backups containing active customer session IDs and cart contents are exposed via an unauthenticated S3 bucket. | Data Store: T + I + D |
| **Customer Cart State (Data Store)** | Denial of Service (D) | A memory exhaustion attack floods Redis with large ephemeral keys, evicting active user sessions and crashing the cache cluster. | Data Store: T + I + D |
| **Cart Request Payload (Data Flow)** | Tampering (T) | Man-in-the-middle network interception alters JSON item prices in transit between the web client and the API gateway. | Data Flow: T + I + D |
| **Cart Request Payload (Data Flow)** | Information Disclosure (I) | Plaintext transmission of payment tokens and customer credentials over unencrypted local Wi-Fi networks. | Data Flow: T + I + D |
| **Cart Request Payload (Data Flow)** | Denial of Service (D) | Network-layer packet flooding drops legitimate cart synchronization requests during peak flash sales. | Data Flow: T + I + D |
