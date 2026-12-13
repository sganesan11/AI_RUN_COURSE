# 04-evidence.md — Security Control Implementation & Audit Evidence Pack

## 1. Control Identity
* **Control Name:** Asymmetric RS256 JWT Validation & Claim Enforcement Control
* **Framework Mapping:** SOC 2 CC6.1 (Logical Access Controls) / ISO 27001:2022 Annex A 9.4.2 (Secure Log-on Procedures)
* **Plain-Language Description:** Replaces weak shared HMAC secrets with asymmetric RS256 public-key verification and enforces strict validation of issuer (`iss`), audience (`aud`), and administrative privilege claims on all cart and checkout API routes.
* **Scope:** Cart & Checkout Service API Gateway ingress and microservice authentication middleware across all 22 regional markets.
* **Named Owner:** Elena Rostova (Principal Identity & Access Management Engineer, as established in K 9.W.4).

---

## 2. Test Method & Bypass-Case Proof
* **Commit SHA:** `a4f89c2` (Branch: `feature/rs256-jwt-enforcement`)
* **Test Date:** December 14, 2026
* **Verbatim Test Procedure:** 
  1. Spun up the local Cart & Checkout test container.
  2. Executed a test request containing a forged JWT signed with an arbitrary weak HMAC secret (`secret123`) claiming administrative privileges (`"role": "admin"`).
  3. Executed a valid test request signed with the correct private RS256 key to confirm happy-path continuity.
* **Log File Path:** `tests/logs/jwt-bypass-test.log`
* **Actual Test Output:**
  ```text
  [2026-12-14T01:48:10.102Z] INFO: Ingress Gateway received request to POST /api/v1/cart/admin
  [2026-12-14T01:48:10.105Z] WARN: JWT signature verification failed for algorithm HS256 / forged key. Expected RS256 public key.
  [2026-12-14T01:48:10.106Z] ERROR: Access denied for principal with forged admin claim. Token rejected with HTTP 401 Unauthorized.
  [2026-12-14T01:48:10.107Z] AUDIT: Security event logged - SIEM Alert ID #SEC-8841 (Token Forgery Attempt detected from IP 192.0.2.45).
  ```

---

## 3. Monitoring & Alerting (Design Intent)
* **Metric to Alert On:** Rate of JWT signature validation failures (`jwt_signature_invalid_total`) combined with administrative claim escalation attempts.
* **Threshold:** > 3 failures within a 60-second window from a single IP address or client principal.
* **On-Call Paged:** Security Operations Center (SOC) on-call engineer (Marcus Vance / Secondary: SRE Rotational Pager).
* **Status:** *Design Intent / Implementation Target* — Automated SIEM alerting rules are provisioned in Terraform but have not yet fired against live production traffic (no live review cycle has run yet).

---

## 4. Audit Trail & Retention
* **Log Location:** Centralized immutable SIEM cluster (`s3://meridian-audit-logs-eu-central-1/cart-auth/`).
* **Retention Period & Legal Basis:** Retained for 7 years to comply with EU financial transaction audit mandates and GDPR accountability logging requirements.
* **Immutability Mechanism:** Write-Once-Read-Many (WORM) S3 Object Lock enabled with strict IAM write-only access policies.
* **Access Control:** Restricted strictly to Security Operations and Compliance Auditors via Multi-Factor Authentication (MFA) and least-privilege IAM roles.
