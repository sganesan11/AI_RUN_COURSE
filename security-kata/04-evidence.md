# Kata 9.W.5 — Security Control Implementation & Audit Evidence Pack

> **Evidence status:** Draft pending execution and Git verification. Replace all `[TO COMPLETE]` fields with actual results. Do not mark the control verified until the bypass test passes.

## 1. Control Identity

- **Control name:** RS256 JWT signature and claim validation for Cart & Checkout Service
- **Source mitigation:** `03-mitigation.md`, Control 1 (Preventive Control), from Kata 9.W.4
- **Threat addressed:** Forged JWT claiming administrative privileges (STRIDE: Spoofing / Elevation of Privilege)
- **Framework mapping:** SOC 2 CC6.1 (logical access controls); ISO/IEC 27001:2022 Annex A 8.5 (secure authentication). Confirm the applicable framework with the security champion.
- **Plain-language description:** Validate JWT signatures using a trusted RSA public key and explicitly allow only RS256. Check issuer, audience, expiration and required claims. Return authentication rejection (401) for invalid tokens and authorization rejection (403) for valid non-admin tokens attempting admin operations.
- **Implemented scope:** Local Python JWT validation component in `auth-validator.py`; tested by `test_security.py`. **Not yet demonstrated:** enforcement on live Cart & Checkout API routes, production key management or automated key rotation.
- **Control owner (Kata 9.W.4):** Elena Rostova, Principal Identity & Access Management Engineer.
- **Residual-risk owner (Kata 9.W.4):** Tomás Reyes, Principal Platform Architect.
- **Implementation artifacts:** `auth-validator.py`, `test_security.py`, `requirements.txt`.

## 2. Test Method and Bypass-Case Proof

- **Git branch:** `feature/rs256-jwt-enforcement`
- **Implementation commit SHA:** `[TO COMPLETE: paste full output of git rev-parse HEAD after implementation commit]`
- **Test date and time (with timezone):** `[TO COMPLETE: actual execution timestamp]`
- **Environment:** Local Python virtual environment; dependency versions recorded in `requirements.txt` (installed versions can be captured with `python -m pip freeze`).
- **Verbatim test procedure:**
  1. Install dependencies: `python -m pip install -r requirements.txt`
  2. Run: `python -m pytest test_security.py -v`
  3. Save the **actual** command output to `tests/logs/jwt-bypass-test.log` using a terminal redirection or `tee` / PowerShell `Tee-Object`.
  4. Inspect the log and record the results below. Do not replace real output with expected output.
- **Primary bypass input:** JWT with `alg=HS256`, signed using attacker-controlled `secret123`, and payload `role=admin`, sent to the RS256-only validator with `require_admin=True`.
- **Expected primary bypass result:** Validator returns `{"status": 401, ...}`; test `test_forged_hs256_token` passes.
- **Additional tests:** `test_wrong_rsa_key` (401), `test_non_admin_access` (403), `test_invalid_audience` (401), `test_valid_admin_token` (200).
- **Actual bypass-test output (verbatim excerpt):**

  ```text
  [TO COMPLETE: paste relevant actual pytest output from tests/logs/jwt-bypass-test.log]
  ```

- **Test result:** `[TO COMPLETE: PASS / FAIL based on actual execution]`
- **Evidence log path:** `tests/logs/jwt-bypass-test.log`
- **Limitation:** These are local component-level return statuses, not verified HTTP response codes from a deployed API. No API integration test is claimed.

## 3. Monitoring and Alerting

**Status: DESIGN INTENT — not implemented.**

- **Proposed metric:** `jwt_signature_invalid_total`, with separate tags for invalid algorithm, signature, issuer and audience (without logging raw tokens).
- **Proposed alert threshold:** More than 3 invalid JWT attempts within 60 seconds per client identity or source IP. Tune to production traffic and false-positive rates.
- **Proposed pager:** Marcus Vance, SOC on-call engineer; SRE rotation as backup, subject to team confirmation.
- **Proposed action:** Alert SOC and investigate repeated admin-token forgery attempts.
- **Current evidence:** `test_security.py` demonstrates rejection behavior only. No live metrics, SIEM alert, pager integration, or review cycle has been implemented or verified.

## 4. Audit Trail, Retention and Access

- **Actual evidence location:** `tests/logs/jwt-bypass-test.log` in the kata repository (after test execution and commit).
- **Source and test artifacts:** `auth-validator.py`, `test_security.py`, `requirements.txt`.
- **Retention period:** No formally approved retention period established for this local kata evidence; retain according to repository/training policy once confirmed.
- **Legal basis:** Synthetic training test data only; no customer data is required. No production personal-data retention basis is asserted.
- **Immutability mechanism:** None — kata artifact. Git commit history provides version traceability, not immutable/WORM storage.
- **Access control:** Local filesystem permissions and repository permissions; repository visibility and specific access list `[TO COMPLETE if applicable]`.
- **Production logging:** Not implemented or evidenced. No S3 Object Lock, centralized SIEM storage, or seven-year retention is claimed.

## Submission Checklist

- [ ] RS256 validator source committed to `feature/rs256-jwt-enforcement`.
- [ ] Actual forged-token bypass test passed; output captured in `tests/logs/jwt-bypass-test.log`.
- [ ] Full implementation commit SHA and actual test date recorded above.
- [ ] All four evidence blocks completed with no unsupported claims.
- [ ] `04-evidence.md` committed in a follow-up commit.
