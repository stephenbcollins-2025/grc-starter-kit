# Backup and Recovery Policy

| | |
|---|---|
| **Owner** | Head of IT · **Approver** CISO · **Review** annually or after a major incident |
| **Applies to** | All production systems, SaaS data stores and endpoints holding Confidential or Restricted data |
| **Maps to** | NIST CSF 2.0 PR.DS-11, RC.RP-01 to RC.RP-03 · CIS v8 11 · ISO 27001:2022 8.13, 5.30 · SOC 2 A1.2, A1.3 · PCI DSS 4.0 12.10.1 · HIPAA 164.308(a)(7) |

## 1. Purpose
Make sure the company can restore its data and systems after ransomware, deletion, corruption or an outage, within times the business has agreed.

## 2. Recovery objectives

| Tier | Examples | Recovery point (RPO) | Recovery time (RTO) |
|---|---|---|---|
| **Tier 1** | Customer-facing apps, payment and health records | 1 hour | 4 hours |
| **Tier 2** | Email, file shares, finance systems | 24 hours | 24 hours |
| **Tier 3** | Internal tools, archives | 7 days | 5 days |

## 3. Policy statements
1. **3-2-1-1.** Keep at least three copies of data, on two kinds of storage, with one copy off-site and one copy **immutable or offline** so ransomware can't encrypt or delete it.
2. **Separate credentials.** Backup systems use accounts and MFA separate from the production domain. Domain administrators can't delete backups.
3. **Encryption.** Backups are encrypted in transit and at rest; keys are stored apart from the backups.
4. **SaaS data.** Business-critical SaaS (email, file storage, CRM) is backed up with a third-party tool; provider retention alone is not a backup.
5. **Monitoring.** Failed backup jobs alert the IT team and are fixed or explained within one business day.
6. **Restore testing.** Restore a sample of Tier 1 data **quarterly** and every tier **annually**. Record the time taken against the RTO and fix any gaps.
7. **Retention.** Keep daily backups for 30 days, monthly for 12 months, and longer where law requires (for example 6 years for HIPAA documentation).
8. **Recovery plans.** Each Tier 1 system has a written recovery runbook, tested in the annual exercise alongside the [Incident Response Plan](incident_response_plan.md).

## 4. Exceptions
Systems that can't meet their tier's objectives are recorded in the risk register with a remediation plan or a documented acceptance.
