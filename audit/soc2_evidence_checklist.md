# SOC 2 Type II evidence checklist (Security criteria)

What an auditor typically asks for, by Trust Services Criterion. For a Type II report, evidence must cover the **whole observation period** (usually 6–12 months), not one point in time. Sample-based controls (access reviews, onboarding, offboarding, changes) need evidence for every occurrence the auditor samples.

| TSC | Control | Evidence to collect | Frequency | Owner | Status |
|---|---|---|---|---|---|
| CC1.1 | Code of conduct acknowledged | Signed acknowledgements for all staff | At hire + annually | HR | ☐ |
| CC1.4 | Security awareness training | LMS completion report; phishing-simulation results | Annually / quarterly | HR | ☐ |
| CC1.4 | Background checks | Check confirmation for sampled new hires | At hire | HR | ☐ |
| CC2.2 | Policies communicated | Policy portal; acknowledgement records | Annually | CISO | ☐ |
| CC3.2 | Risk assessment | Dated risk register; leadership review minutes | Annually | CISO | ☐ |
| CC4.1 | Control monitoring | Vulnerability scan reports; penetration test report + remediation | Monthly / annually | Security | ☐ |
| CC5.3 | Policies approved | Policy documents with approval date and version | Annually | CISO | ☐ |
| CC6.1 | MFA enforced | Identity-provider MFA enforcement setting + user report | Quarterly | IT Ops | ☐ |
| CC6.1 | Encryption | Disk-encryption compliance report; TLS configuration; KMS settings | Quarterly | IT Ops | ☐ |
| CC6.2 | Onboarding approvals | Ticket with manager approval for sampled joiners | Per event | IT Ops | ☐ |
| CC6.2 | Offboarding | HR termination list vs. account-disable timestamps | Per event | IT Ops | ☐ |
| CC6.3 | Access reviews | Signed quarterly user-access reviews with removals completed | Quarterly | System owners | ☐ |
| CC6.6 | Network protection | Firewall / security-group rules; review records | Semi-annually | IT Ops | ☐ |
| CC6.8 | Malware protection | EDR coverage report (all endpoints, agents healthy) | Monthly | IT Ops | ☐ |
| CC7.1 | Configuration and vulnerability management | Hardening baseline; patch compliance; scan results within SLA | Monthly | IT Ops | ☐ |
| CC7.2 | Security monitoring | SIEM alert rules list; sample of alerts with triage notes | Continuous | Security | ☐ |
| CC7.3–7.5 | Incident response | IR plan; tabletop exercise report; incident tickets + post-mortems | Annually / per event | Security | ☐ |
| CC8.1 | Change management | Sampled changes showing ticket, peer review, approval, testing, deploy | Per event | Engineering | ☐ |
| CC9.2 | Vendor management | Vendor inventory with risk tier; SOC 2 reports for critical vendors; review notes | Annually | Procurement | ☐ |
| A1.2 | Backups | Backup job success logs; encryption; off-site/immutable copy | Daily / monthly | IT Ops | ☐ |
| A1.3 | Recovery testing | Restore-test record with RTO/RPO met | Semi-annually | IT Ops | ☐ |

**Tip:** automate evidence where you can. Scheduled exports of MFA status, EDR coverage and access lists into a dated evidence folder make the audit a retrieval exercise instead of a scramble.
