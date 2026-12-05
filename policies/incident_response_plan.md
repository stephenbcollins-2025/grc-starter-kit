# Incident Response Plan

| | |
|---|---|
| **Owner** | CISO · **Tested** at least annually by a tabletop exercise · **Maps to** NIST SP 800-61r2 · NIST CSF 2.0 RS / RC · CIS v8 17 · ISO 27001:2022 5.24–5.28 · SOC 2 CC7.3–CC7.5 · PCI DSS 4.0 12.10 |

## 1. Severity levels

| Sev | Definition | Examples | Response time | Who is engaged |
|---|---|---|---|---|
| **1 Critical** | Business stopped, or confirmed breach of regulated data | Ransomware spreading; customer PII exfiltrated | 15 min, 24/7 | Incident commander, leadership, legal, comms |
| **2 High** | Confirmed compromise, contained to a few systems | Admin account takeover; malware on a server | 1 hour | Incident commander, IT, security |
| **3 Medium** | Suspicious activity, not yet confirmed | Impossible-travel login; EDR alert | 4 business hours | Security on-call |
| **4 Low** | Policy violation or minor event | Lost encrypted laptop; spam wave | Next business day | Security |

## 2. Roles
- **Incident commander:** owns decisions and the timeline; doesn't do hands-on analysis.
- **Technical lead:** directs investigation and containment.
- **Scribe:** keeps the timestamped log of decisions and actions.
- **Legal / privacy:** decides on notification duties (regulators, customers, card brands, insurer).
- **Communications:** handles internal updates and external statements, approved by legal.

## 3. Phases
1. **Preparation:** contact list, out-of-band communication channel (in case email is compromised), logging in place, playbooks, retainer with a forensics firm, cyber-insurance hotline.
2. **Detection & analysis:** triage the alert, set severity, open an incident record, and preserve evidence (memory, disk images, logs) *before* making changes. Keep chain-of-custody records.
3. **Containment:** short-term (isolate hosts, disable accounts, block indicators), then long-term (rebuild clean systems, segment the network).
4. **Eradication:** remove malware and persistence, close the entry point, reset affected credentials.
5. **Recovery:** restore from known-good backups, monitor closely for 30 days, return to normal operations with the system owner's sign-off.
6. **Post-incident review:** within 10 business days, a blameless review covering timeline, root cause, what worked and what didn't, and actions with owners and dates. Lessons feed into the risk register and this plan.

## 4. Notification
Legal assesses notification duties on any Sev 1 or Sev 2 involving personal, payment or health data. Examples: state breach laws; PCI DSS (card brands and acquirer); HIPAA (60 days); SEC Form 8-K Item 1.05 for public companies (4 business days after a materiality determination). Never delay containment to finish notification analysis.

## 5. Playbooks
Ransomware · business email compromise · cloud credential theft · lost or stolen device · insider data theft · DDoS. Each playbook lists triggers, first 15 minutes, containment options, evidence to collect, and who to call.
