# 3. OKRs: Acme Invoicing, Q1 2027

Skill: [okr-writer](../../skills/okr-writer/SKILL.md) · Scenario: [Acme Invoicing](README.md) (fictional) · Previous step: [roadmap](02-roadmap.md)

## Input

> Review our draft Q1 OKRs and rewrite them. They should match the roadmap we agreed.
>
> **Objective: Improve onboarding and payments**
> - KR1: Launch guided setup
> - KR2: Launch the Pay now button
> - KR3: Increase activation
> - KR4: Fix the audit findings
> - KR5: Make customers happier
>
> Current numbers: activation 22%; median 11 days from invoice sent to paid; 35% of invoices paid online; payment failures 0.4% of online payments; 6 open high-severity audit findings.

## Output

### Review of the draft

| Original | Problem | Rewrite |
|---|---|---|
| Objective: Improve onboarding and payments | Describes areas of work, not an outcome; mixes two unrelated goals | Split into two objectives: getting paid fast, and passing the audit |
| KR1: Launch guided setup | Output, not outcome: it can ship and change nothing | Move to initiatives; measure activation instead |
| KR2: Launch the Pay now button | Output, not outcome | Move to initiatives; measure share of invoices paid online |
| KR3: Increase activation | No baseline, target or definition | 14-day activation from 22% to 30% |
| KR4: Fix the audit findings | Not measurable as written; belongs to a different goal | Open high-severity findings from 6 to 0 by Feb 28 |
| KR5: Make customers happier | Not measurable; no data source | Dropped for Q1: no satisfaction baseline exists. Measure it this quarter for Q2 |
| (missing) | No guardrail: pushing online payments could raise failures | Add a guardrail on payment failure rate |

### Rewritten OKRs

## OKRs: Acme Invoicing growth team, Q1 2027
Strategy: New businesses that get paid on their first invoice stay with Acme; most that don't, churn. This quarter we focus on getting new businesses paid within two weeks, while passing the security audit that is due on February 28.

### Objective 1: New businesses get paid through Acme in their first two weeks  (Aspirational: 70% of the way is a good result)
| # | Key result | Baseline | Target | Owner | Data source |
|---|---|---|---|---|---|
| KR1 | Share of new businesses with a first invoice paid within 14 days of sign-up | 22% | 30% | Growth PM | Activation dashboard |
| KR2 | Median days from invoice sent to paid, for first invoices | 11 | 7 | Payments engineer | Invoice events table |
| KR3 | Share of invoices paid online (card or ACH) | 35% | 50% | Payments engineer | Payments dashboard |
| KR4 (guardrail) | Failed online payments, as a share of attempts | 0.4% | Stays at or below 0.5% | Payments engineer | Payment processor reports |

Initiatives: guided first-invoice setup, Pay now button (card + ACH), automatic payment reminders.

### Objective 2: Acme passes its security audit with nothing left open  (Committed: 100% expected)
| # | Key result | Baseline | Target | Owner | Data source |
|---|---|---|---|---|---|
| KR1 | Open high-severity audit findings | 6 | 0 by Feb 28 | Platform engineer | Audit tracker |
| KR2 | Critical vulnerabilities patched within 7 days of discovery | [baseline: TBD] | 100% | Platform engineer | Security issue tracker |

Initiatives: security audit fixes; a weekly vulnerability triage meeting.

### Baselines to establish
- **Patch time (O2 KR2):** pull last year's critical vulnerabilities from the security tracker in the first week of January.
- **Customer satisfaction:** add a one-question survey after the first paid invoice, so Q2 can set a satisfaction KR.

### Risks and dependencies
- O1 depends on the payment processor approving ACH. Without ACH, KR3 is at risk, since many small businesses' clients prefer paying by bank transfer.
- Audit work comes first; if the re-test finds new issues, reminders slip and KR2 is at risk.

### How we will track
Weekly KR check-in in the team meeting, monthly update to leadership. Each KR is scored 0.0–1.0 at the end of the quarter; for Objective 1, an average of 0.7 counts as success.
