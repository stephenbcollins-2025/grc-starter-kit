# Access Control Policy

| | |
|---|---|
| **Owner** | CISO · **Approver** Leadership team · **Review** annually or after a material change |
| **Applies to** | All workforce members, contractors and systems that store or process company data |
| **Maps to** | NIST CSF 2.0 PR.AA · CIS v8 5, 6 · ISO 27001:2022 5.15–5.18, 8.2, 8.5 · SOC 2 CC6.1–CC6.3 · PCI DSS 4.0 req. 7, 8 |

## 1. Purpose
Make sure only authorized people and services can reach company systems and data, with the minimum access they need.

## 2. Policy statements
1. **Unique identities.** Every person and service uses a unique account. Shared accounts are prohibited, except break-glass accounts kept in the password vault with check-out logging.
2. **Least privilege.** Access is granted by role, approved by the data owner, and limited to what the job requires. Administrative rights are held in a separate account from day-to-day email and browsing.
3. **Multi-factor authentication** is required for: all remote access, all cloud and SaaS consoles, email, all privileged accounts, and any system in PCI scope. Phishing-resistant MFA (FIDO2 / passkeys) is required for administrators.
4. **Single sign-on.** Business applications are connected to the identity provider where supported, so disabling one account removes all access.
5. **Joiner / mover / leaver.**
   - **Joiners** get access only after HR confirms the start and the manager submits an approved request.
   - **Movers** lose old-role access within 5 business days of the change.
   - **Leavers** are disabled **by end of the last working day** (immediately for involuntary terminations).
6. **Access reviews.** Owners review user access to critical systems **quarterly** and privileged access **monthly**. Removals are completed within 5 business days and the evidence is kept for audit.
7. **Passwords.** Minimum 14 characters, checked against breached-password lists, no forced periodic rotation unless compromise is suspected (NIST SP 800-63B).
8. **Service accounts and keys.** Each has a named owner, no interactive logon, and credentials kept in a secrets manager. Rotate them at least every 90 days, or use short-lived credentials.
9. **Session controls.** Screens lock after 15 minutes idle. Privileged sessions are logged.
10. **Logging.** Authentication events and privilege changes are sent to the SIEM and kept for at least 12 months.

## 3. Exceptions
Exceptions need a documented business reason, compensating controls, CISO approval, and an expiry date of no more than 12 months. They're tracked in the risk register.

## 4. Enforcement
Violations may result in access removal and disciplinary action. Compliance is checked through access reviews and internal audit.
