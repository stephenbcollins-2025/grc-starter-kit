# Vendor Risk Management Policy

| | |
|---|---|
| **Owner** | CISO with Procurement · **Approver** Leadership team · **Review** annually |
| **Applies to** | Every third party that stores, processes or can reach company data or systems, including SaaS and AI vendors |
| **Maps to** | NIST CSF 2.0 GV.SC-01 to GV.SC-10 · CIS v8 15 · ISO 27001:2022 5.19–5.22 · SOC 2 CC9.2 · PCI DSS 4.0 12.8 · HIPAA 164.308(b)(1), 164.314(a) |

## 1. Purpose
Make sure suppliers protect company data to the same standard the company does, and that the risk they add is known, owned and accepted.

## 2. Tiering
Every vendor is tiered before contract signature using the [vendor questionnaire](../vendor/vendor_risk_questionnaire.csv).

| Tier | Criteria | Due diligence before signing | Reassessment |
|---|---|---|---|
| **1 Critical** | Restricted data, production access, or a failure would stop operations | Questionnaire, SOC 2 Type II or ISO 27001 certificate, pen test summary, security review call | Annually |
| **2 High** | Confidential data or single sign-on into company systems | Questionnaire and SOC 2 Type II, ISO 27001 certificate or equivalent | Every 2 years |
| **3 Low** | Public or Internal data only, no system access | Questionnaire short form | At renewal |

## 3. Policy statements
1. **No data before review.** No vendor receives Confidential or Restricted data until its tier review is complete and approved.
2. **Contract terms.** Tier 1 and 2 contracts include: security requirements, breach notification within 72 hours, right to audit or receive audit reports, subprocessor disclosure, and data return or deletion at exit. PHI requires a business associate agreement.
3. **AI vendors** also disclose whether customer data is used for model training, where data is processed, and how long prompts and outputs are kept. Training on company data is opt-out by default.
4. **Findings.** Gaps found in review get a remediation date or a documented risk acceptance in the risk register.
5. **Inventory.** Procurement keeps a register of all vendors with tier, data types, owner and next review date.
6. **Offboarding.** At contract end, access is revoked and written confirmation of data deletion is obtained.

## 4. Exceptions
Urgent purchases may start with a CISO-approved exception that expires in 90 days, during which the full review is completed.
