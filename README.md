# GRC Starter Kit

[![CI](https://github.com/stephenbcollins-2025/grc-starter-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/stephenbcollins-2025/grc-starter-kit/actions/workflows/ci.yml)

**A working governance, risk and compliance program for a small-to-mid-size company:**
- a NIST CSF 2.0 gap assessment
- a scored risk register with an appetite check
- a six-framework control crosswalk, including the HIPAA Security Rule
- six core policies
- a scored vendor risk questionnaire
- a SOC 2 evidence checklist
- a script that turns the data into a one-page leadership report

All examples use a fictional sample organization. Fork it and replace the data with your own.

> Initial version published Dec 2026; development continues in the open through issues and pull requests.

## What's inside

| Path | What it is |
|---|---|
| [`assessment/nist_csf2_gap_assessment.csv`](assessment/nist_csf2_gap_assessment.csv) | All 22 NIST CSF 2.0 categories across the 6 functions (including the new **Govern** function), with current and target tier, owner, evidence and gap notes |
| [`risk/risk_register.csv`](risk/risk_register.csv) | 8 risks scored likelihood × impact (1–25), each with existing controls, treatment (mitigate / transfer / accept), residual score, owner, CSF reference and due date |
| [`crosswalk/control_crosswalk.csv`](crosswalk/control_crosswalk.csv) | 19 control areas mapped across **NIST CSF 2.0 · CIS Controls v8 · ISO 27001:2022 Annex A · SOC 2 TSC · PCI DSS 4.0 · HIPAA Security Rule (45 CFR 164)**. Implement once, evidence many times |
| [`policies/access_control_policy.md`](policies/access_control_policy.md) | Least privilege, MFA, joiner/mover/leaver timelines, quarterly access reviews, NIST SP 800-63B passwords |
| [`policies/acceptable_use_policy.md`](policies/acceptable_use_policy.md) | Rules for devices, software, data handling and generative AI tools |
| [`policies/data_classification_policy.md`](policies/data_classification_policy.md) | Four levels (Public to Restricted) with handling rules, retention and disposal |
| [`policies/vendor_risk_management_policy.md`](policies/vendor_risk_management_policy.md) | Vendor tiers, due diligence, contract terms and AI vendor questions |
| [`policies/backup_and_recovery_policy.md`](policies/backup_and_recovery_policy.md) | RPO and RTO by tier, 3-2-1-1 backups, quarterly restore tests |
| [`vendor/vendor_risk_questionnaire.csv`](vendor/) | 13 weighted questions with a scoring guide and approval thresholds |
| [`policies/incident_response_plan.md`](policies/incident_response_plan.md) | Severity matrix with response times, roles, the NIST SP 800-61 phases, and notification duties (state law, PCI, HIPAA, SEC 8-K Item 1.05) |
| [`audit/soc2_evidence_checklist.md`](audit/soc2_evidence_checklist.md) | Type II evidence by Trust Services Criterion, with frequency and owner |
| [`reports/grc_summary.md`](reports/grc_summary.md) | Generated leadership summary: maturity by function, largest gaps, risk table, inherent vs. residual heat maps |

## The report, generated from the data

```bash
python scripts/grc_report.py          # validate the CSVs and rebuild reports/grc_summary.md
```

Sample output:

| Function | Avg current | Avg target | Gap |
|---|---|---|---|
| GOVERN | 1.3 | 3.0 | 1.7 |
| IDENTIFY | 1.3 | 3.3 | 2.0 |
| PROTECT | 2.0 | 3.2 | 1.2 |
| **DETECT** | **1.0** | **3.5** | **2.5** |
| RESPOND | 1.2 | 3.0 | 1.8 |
| RECOVER | 1.0 | 3.0 | 2.0 |

> Planned treatments cut total risk exposure from **103** to **47** (54% reduction). Still above appetite after treatment: R-01 (ransomware), R-05 (unpatched edge services). These need leadership sign-off.

## Built-in quality checks

The validator runs in CI and catches the mistakes auditors find:
- a residual risk scored **higher** than its inherent risk
- an **accepted** risk that exceeds the risk appetite
- a risk with **no owner**, or a duplicate ID
- a treatment outside mitigate / transfer / avoid / accept
- a CSF category filed under the wrong function, or a current tier above its target
- a crosswalk row missing a framework mapping, or a HIPAA reference that isn't a 45 CFR 164 citation
- a report that's out of date with its data

## Using it

1. Replace the sample rows with your organization's assessment: interview control owners and collect evidence.
2. Agree the risk appetite with leadership (`APPETITE` in `scripts/grc_report.py`).
3. Score the risks, assign owners and dates, and run the report each quarter for the risk committee.
4. Use the crosswalk to plan one control set that satisfies every framework you're audited against.

*The crosswalk is indicative. Confirm each mapping against the official sources (NIST OLIR, CIS, AICPA, PCI SSC, HHS) before relying on it for an audit.*

## Stack
`NIST CSF 2.0` · `CIS Controls v8` · `ISO/IEC 27001:2022` · `SOC 2` · `PCI DSS 4.0` · `HIPAA Security Rule` · `NIST SP 800-61 / 800-63B` · `Python` · `GitHub Actions`

---
Stephen Collins · [LinkedIn](https://linkedin.com/in/stephen-b-collins) · MIT License
