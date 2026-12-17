# Vendor risk questionnaire

Used by the [Vendor Risk Management Policy](../policies/vendor_risk_management_policy.md) to tier and score suppliers.

## Scoring

1. Send Tier 1 and Tier 2 vendors every question; send Tier 3 vendors the `short_form = yes` questions.
2. Score each answer: **Yes with evidence** = full weight · **Yes, no evidence** = half weight · **No** = 0. Weights total 100.
3. Read the result:

| Score | Outcome |
|---|---|
| 85–100 | Approve |
| 70–84 | Approve with remediation dates in the contract |
| Below 70, or **No** on VQ-03, VQ-05 or VQ-11 | Escalate to the CISO; sign only with a documented risk acceptance |

4. Record the score, gaps and next review date in the vendor register, and any accepted gap in [`risk/risk_register.csv`](../risk/risk_register.csv).
