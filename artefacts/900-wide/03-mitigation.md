# 03-mitigation.md — Critical Risk Mitigation & Residual Risk Contract

## 1. Top Critical Risk Overview (from `02-risks.csv`)

| # | Element | Category | Threat | Likelihood | L Rationale | Impact | I Rationale | Severity | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 5 | Cart & Checkout Service | Spoofing | An attacker crafts a forged JWT claiming administrative privileges to bypass cart validation rules. | H | Token validation logic previously relied on weak HMAC secrets vulnerable to brute-forcing. | Critical | Complete system compromise, privilege escalation, and arbitrary database manipulation across all regions. | Critical | Migrate to asymmetric RS256 signing with automated key rotation. |

### Blast Radius & Impact Note
- **Top Critical Risk:** Threat #5 (Forged JWT administrative privilege escalation via weak HMAC secrets).
- **Data at Risk:** Full customer PII databases, payment tokens, and order history across all **22 regional markets** and **~450,000 active European shoppers**.
- **Systems & Infrastructure at Risk:** All backend microservice clusters, SAP ECC synchronization layers, and Redis cache nodes supporting **1,400 physical retail stores**.
- **Impact Scale:** Complete omnichannel operational shutdown, potential unauthorized financial transactions, and severe regulatory GDPR non-compliance penalties.

---

## 2. Three-Class Mitigation Controls

### Control 1: Preventive Control
* **Name / Action:** Scope JWT signing and token validation to asymmetric RS256 with strict key rotation and audience/issuer (`aud`/`iss`) claim validation.
* **Threat Property Closed:** Authentication Integrity & Cryptographic Verifiability.
* **STRIDE Category Alignment (Spoofing):** Directly addresses Spoofing (`S`) by eliminating the vulnerability of shared/weak HMAC secrets that allowed attackers to forge administrative tokens. By enforcing asymmetric public/private key pairs managed via secure hardware (AWS KMS / Vault), unauthorized token creation is mathematically prevented.
* **Accountable Individual:** Elena Rostova (Principal Identity & Access Management Engineer).
* **Concrete Deadline:** January 13, 2027 (Within 30 days).

### Control 2: Detective Control
* **Name / Action:** Implement automated real-time SIEM anomaly detection and audit logging for all administrative claims and unexpected token signature validation failures.
* **Threat Property Closed:** Non-Repudiation & Real-Time Attack Visibility.
* **STRIDE Category Alignment (Spoofing / Elevation of Privilege):** Matches Spoofing (`S`) by ensuring that any attempt to present a forged, tampered, or improperly signed token immediately triggers an alert in the security operations center (SOC), recording the source IP, user-agent, and failure reason before execution.
* **Accountable Individual:** Marcus Vance (Lead Security Operations Center Engineer).
* **Concrete Deadline:** January 13, 2027 (Within 30 days).

### Control 3: Responsive Control
* **Name / Action:** Deploy a dynamic feature-flag kill switch and automated session-revocation circuit breaker for administrative endpoints.
* **Threat Property Closed:** Damage Containment & Blast Radius Limitation.
* **STRIDE Category Alignment (Spoofing / Tampering):** Aligns with Spoofing/Tampering (`S`/`T`) by providing an immediate responsive mechanism to isolate the authentication gateway, invalidate compromised token sessions globally across all 22 regions within seconds, and fall back to strict multi-factor authentication without requiring a full microservice redeployment.
* **Accountable Individual:** Tomás Reyes (Principal Platform Architect).
* **Concrete Deadline:** January 13, 2027 (Within 30 days).

---

## 3. Residual-Risk Acceptance Contract (Block 4 Five-Field Contract)

1. **Risk Statement:** 
   - *Cause:* Complex distributed microservices relying on legacy or misconfigured token validation parameters.
   - *Event:* A sophisticated attacker attempts zero-day token forgery or exploits secondary key-cache synchronization lags during cryptographic key rotation windows.
   - *Consequence:* Brief localized privilege elevation or unauthorized administrative API access prior to automated circuit-breaker trip.
2. **Named Owner:** Tomás Reyes (Principal Platform Architect).
3. **Expiry Date:** June 14, 2027 (6-month review cycle).
4. **Re-evaluation Triggers:** 
   - Any security incident or failed penetration test attempt targeting JWT validation endpoints.
   - Addition of new microservices or authentication realms to the API gateway ingress.
   - Changes to identity provider (IdP) federation or key rotation frequency.
5. **Approver:** Dr. Aris Thorne (Chief Information Security Officer).
