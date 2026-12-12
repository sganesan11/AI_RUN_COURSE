# Asset Inventory: cart-api Solution

| Asset Name | Classification Rank | Rationale |
|---|---|---|
| **1. Customer Payment Tokens & Credentials** | **HIGH** | Direct access to financial transactions; leakage leads to immediate financial fraud and regulatory compliance violations. |
| **2. Customer Personally Identifiable Information (PII)** | **HIGH** | Includes names, emails, and address history; exposure violates GDPR/CCPA and triggers legal liability. |
| **3. EPAM DIAL API Gateway Keys** | **HIGH** | Grants programmatic access to enterprise LLM resources; compromise allows unauthorized high-volume AI usage and resource costs. |
| **4. Order History & Transaction Logs** | **MEDIUM** | Proprietary business data detailing sales volume and user behaviour; valuable for competitive intelligence but not directly destructive if exposed. |
| **5. Operational Metrics & Application Logs** | **LOW** | System health telemetry and debugging output; necessary for operations but contains no sensitive customer or financial data. |
