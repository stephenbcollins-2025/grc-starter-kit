# Data Classification Policy

| | |
|---|---|
| **Owner** | CISO · **Approver** Leadership team · **Review** annually or after a material change |
| **Applies to** | All company data in any form, and everyone who creates, stores or shares it |
| **Maps to** | NIST CSF 2.0 ID.AM-07, PR.DS-01, PR.DS-02 · CIS v8 3 · ISO 27001:2022 5.12, 5.13 · SOC 2 C1.1 · PCI DSS 4.0 3, 9.4 · HIPAA 164.308(a)(1)(ii)(A), 164.312(e) |

## 1. Purpose
Label data by how much harm its exposure would cause, so each kind gets the right protection and nobody over- or under-protects it.

## 2. Classification levels

| Level | Definition | Examples | Required handling |
|---|---|---|---|
| **Public** | Approved for anyone | Marketing site, published reports | No restrictions on sharing; changes approved by the owner |
| **Internal** | For workforce use; low harm if exposed | Org charts, internal wikis, most email | Company systems only; share outside with a business need |
| **Confidential** | Harm to the company or customers if exposed | Contracts, customer lists, source code, financial plans | Need-to-know access; encrypted in transit and at rest; no personal storage or unapproved AI tools |
| **Restricted** | Serious legal, regulatory or safety harm if exposed | Payment card data, health information (PHI), Social Security numbers, credentials, encryption keys | Named-user access with MFA; encryption required; access logged and reviewed; kept only in approved systems; never in email body or chat |

## 3. Policy statements
1. **Every data set has an owner** who assigns its level and approves access.
2. **Default to Internal** when data is not labeled. Data that combines levels takes the highest one.
3. **Label** documents and systems holding Confidential or Restricted data (document labels, repository tags, data catalog entries).
4. **Retention.** Keep data only as long as the retention schedule or law requires, then delete or destroy it securely.
5. **Disposal.** Wipe or physically destroy media that held Confidential or Restricted data, and keep a certificate of destruction for Restricted data.
6. **Transfers** of Confidential or Restricted data to third parties need a contract with security terms (and a business associate agreement for PHI).
7. **Reclassify** when the data's sensitivity changes, for example when a product launches and its plans become Public.

## 4. Exceptions
Exceptions need a business reason, compensating controls, CISO approval and an expiry date of no more than 12 months.

## 5. Enforcement
Mishandling Restricted data is treated as a security incident and follows the [Incident Response Plan](incident_response_plan.md).
