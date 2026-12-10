# 2. Roadmap: Acme Invoicing, H1 2027

Skill: [roadmap-builder](../../skills/roadmap-builder/SKILL.md) · Scenario: [Acme Invoicing](README.md) (fictional) · Previous step: [prioritization](01-prioritization.md)

## Input

> Turn the prioritized backlog into a roadmap for the first half of 2027. Audience: the leadership team at the planning review. Goals: raise 14-day activation, and pass the security audit. Last year customers also asked a lot for multi-currency, but only a few use foreign currencies.

## Output

## Roadmap: Acme Invoicing, H1 2027
Audience: leadership team · Format: **Now / Next / Later**, because Q1 is committed but Q2 depends on what we learn in Q1.

### Goals
1. **Get new businesses paid fast.** Metric: 14-day activation, 22% → 30% by end of Q1
2. **Pass the security audit.** Metric: open high-severity findings, 6 → 0 by Feb 28, 2027
3. **Keep active businesses on Acme.** Metric: 90-day retention of activated businesses (baseline being measured in Q1)

### Roadmap
| Horizon | Theme | Item | Goal(s) | Confidence | Owner | Depends on |
|---|---|---|---|---|---|---|
| Now (Q1) | Pass the audit | Security audit fixes | 2 | Committed | Platform engineer | Auditor's re-test slot in late February |
| Now (Q1) | Get paid on the first invoice | Guided first-invoice setup | 1 | Committed | Growth (PM + designer) | Design starts in January |
| Now (Q1) | Get paid on the first invoice | Pay now button (card + ACH) | 1 | Committed | Payments engineer | Payment processor's ACH approval |
| Now (Q1) | Get paid on the first invoice | Automatic payment reminders | 1 | Committed | Payments engineer | Email sending limits review |
| Now (Q1) | Fit into how businesses work | Discovery: QuickBooks Online sync | 1, 3 | Exploring | PM | Interviews with 8–10 accounting-heavy customers |
| Next (Q2) | Fit into how businesses work | QuickBooks Online sync | 1, 3 | Planned | Payments engineer | Q1 discovery confirms demand |
| Next (Q2) | Keep businesses on Acme | Instant payouts | 3 | Planned | Payments engineer | Processor pricing; fraud review |
| Later | Fit into how businesses work | Multi-currency invoices | 3 | Exploring | Not assigned | Demand signal from more than ~10% of active businesses |

Capacity: Q1 plans 20 of 26 person-weeks, leaving ~23% for bugs, support and interrupts.

### Dependencies and risks
- **ACH approval from the payment processor** usually takes 4–6 weeks. If it slips past February, the Pay now button launches card-only first, and the activation target is at risk.
- **Audit fixes come first.** If the re-test finds new issues, audit work takes capacity from payment reminders.
- **QuickBooks sync in Q2 depends on discovery.** If interviews don't confirm demand, Q2 moves to instant payouts plus the next activation bet.

### Not on the roadmap (and why)
- **Mobile app redesign:** lowest link to activation (RICE 31); the current app works for sending invoices. Revisit if mobile becomes the main sign-up path.
- **Multi-currency invoices now:** asked for often, but by few businesses (~300 a quarter). Kept in Later until demand grows.

### Decisions and asks
- **Approve the Q1 plan** as above, including the audit work before activation work.
- **Support for the ACH application** from finance, to start in the first week of January.
- **Agreement that Q2 stays open** until the QuickBooks discovery reads out in mid-March.

### Assumptions
- 2 engineers for all of Q1; no one moves to other projects.
- Effort estimates are engineering's December estimates; guided setup has no design yet.
- Activation baseline (22%) is the average of the last two quarters.
