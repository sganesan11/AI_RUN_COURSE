# Security Role-Agent Platform Reference

## Purpose

Document platform compatibility and governance
requirements for the threat-modeling agent.

This reference does not authorize platform usage.

Deployment approval must be confirmed with the
organization's security and AI governance teams.

## Platform Compatibility Matrix

| Platform | Integration | Data Residency | Audit Logging | Compliance Status |
|----------|-------------|----------------|---------------|-------------------|
| EPAM DIAL | Custom assistant | Verify deployment | Verify configuration | Approval required |
| CodeMie | Enterprise AI assistant | Verify deployment | Verify configuration | Approval required |
| Claude Code | Project Skill | Depends on runtime | Verify configuration | Approval required |
| GitHub Copilot | Repository instructions | Depends on plan/configuration | Verify configuration | Approval required |
| Amazon Q | Enterprise assistant | Depends on AWS configuration | Verify configuration | Approval required |
| GitLab Duo | Repository AI assistant | Depends on deployment | Verify configuration | Approval required |
| Cursor | Project rules | Depends on plan/configuration | Verify configuration | Approval required |
| Tabnine | Enterprise AI assistant | Depends on deployment | Verify configuration | Approval required |

## Governance Requirements

1. Do not upload confidential information to
   unapproved AI platforms.

2. Use synthetic or sanitized data for testing.

3. Confirm platform approval before processing
   regulated information.

4. Record the platform used for each evaluation.

5. Keep risk acceptance and security sign-off
   under human ownership.

## Deployment Classification

Current classification:

Internal-only training use.

Production deployment:

Not approved or evaluated as part of this kata.

## Reference System

Meridian Cart & Checkout Service.

Relevant existing artifacts:

- 00-dfd.mmd
- 00-assets.md
- 01-threats.md
- 02-risks.xlsx
- 03-mitigation.md
- 04-evidence.md