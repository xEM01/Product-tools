# 0. Metrics tree: Acme Invoicing

Skill: [metrics-tree](../../skills/metrics-tree/SKILL.md) · Scenario: [Acme Invoicing](README.md) (fictional) · Next step: [prioritization](01-prioritization.md)

## Input

> We need a North Star for Acme before Q1 planning. Leadership tracks revenue and sign-ups, but neither tells the team what to work on.
>
> How we make money: a fee on each invoice paid online (card or ACH). Invoices paid by check are free, and the business marks them paid by hand.
>
> Numbers we have: about 9,000 active businesses (sent an invoice in the last 30 days); they send 1.5 invoices a week on average; 35% of invoices are paid online; payment failures are 0.4% of online payments; about 4,000 businesses sign up per quarter and 22% have a first invoice paid within 14 days.
>
> Teams: Growth (sign-up and onboarding), Invoicing (creating and sending invoices), Payments (getting paid).

## Output

## Metrics tree: Acme Invoicing
Core value: small businesses get paid faster and with less chasing.

### North Star
**Invoices paid through Acme per week**: invoices paid online by card or ACH, counted in the week the payment succeeds · Current: ~4,700 (9,000 × 1.5 × 35% = 4,725)

Why this one: it rises only when a customer actually gets paid, which is the value we sell. It also drives revenue, since each online payment earns a fee, but it can't be pushed up by price changes alone. It is countable weekly, and all three teams can move it.

Considered instead:
- **Online payment volume ($):** closer to revenue, but a few large businesses dominate it, so it can grow while most customers get no value.
- **Active businesses:** counts customers who send invoices but still get paid by check, which earns nothing and is the slow path we want to replace.

### Tree
```mermaid
graph TD
  NS["North Star: invoices paid through Acme per week (~4,700)"] --> A["Active businesses (9,000)"]
  NS --> F["Invoices sent per active business per week (1.5)"]
  NS --> P["Share of invoices paid online (35%)"]
  A --> A1["New activated businesses per quarter (880)"]
  A --> A2["90-day retention of activated businesses (TBD)"]
  A1 --> A1a["Sign-ups per quarter (4,000)"]
  A1 --> A1b["14-day activation rate (22%)"]
  P --> P1["Share of invoices sent with Pay now enabled (TBD)"]
  P --> P2["Share of clients who pay online when offered (TBD)"]
```
Formula: invoices paid through Acme per week = active businesses × invoices sent per active business per week × share of invoices paid online.

### Input metrics
| Metric | Definition | Current | Owner | Data source | Moved by |
|---|---|---|---|---|---|
| 14-day activation rate | New businesses with a first invoice paid within 14 days of sign-up | 22% | Growth | Activation dashboard | Onboarding, first-invoice setup, reminders |
| 90-day retention of activated businesses | Activated businesses still sending invoices 90 days later | [baseline: TBD] | Growth | Cohort report (to build) | Integrations, payouts, reminders |
| Invoices sent per active business per week | Invoices sent ÷ active businesses, weekly | 1.5 | Invoicing | Invoice events table | Recurring invoices, templates, accounting sync |
| Share of invoices paid online | Invoices paid by card or ACH ÷ all invoices marked paid | 35% | Payments | Payments dashboard | Pay now button, ACH, payment reminders |

New activated businesses per quarter (880 = 4,000 sign-ups × 22%) and retention together set the number of active businesses; Growth owns both.

### Guardrails
| Metric | Limit | Protects against |
|---|---|---|
| Failed online payments, as a share of attempts | At or below 0.5% (now 0.4%) | Pushing clients to pay online before card and ACH flows are reliable |
| Disputes and chargebacks, as a share of online payments | Limit to set once measured | Growth in online payments from risky businesses |
| Clients unsubscribing from reminder emails | Limit to set once measured | Reminders so frequent that they annoy our customers' clients |
| Support tickets per new business in its first 30 days | Limit to set once measured | Rushed onboarding that raises activation but confuses people |

### What the tree says about Q1
- **Activation (22%) and share paid online (35%) are the weakest inputs** and the ones the current team can move. Both feed the North Star directly. This sets the goal for [prioritization](01-prioritization.md).
- Invoices per business (1.5 a week) is healthy for small businesses; no Q1 work is needed there.

### Gaps
- **Retention of activated businesses:** build a monthly cohort report in January; it becomes a Q2 goal.
- **Pay now enabled, and paying online when offered:** add tracking with the Pay now launch, so we can tell whether a low online share comes from businesses or from their clients.
- **Guardrail limits:** measure disputes, reminder unsubscribes and early support tickets for four weeks, then set limits.
