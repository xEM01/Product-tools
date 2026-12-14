# 1. Prioritization: Acme Invoicing Q1 backlog

Skill: [prioritization](../../skills/prioritization/SKILL.md) · Scenario: [Acme Invoicing](README.md) (fictional) · Previous step: [metrics tree](00-metrics-tree.md)

## Input

> Prioritize our Q1 backlog. The goal is activation: get more new businesses paid on their first invoice within 14 days (22% today). We have 2 engineers for the quarter. The security audit fixes are due Feb 28 no matter what.
>
> - Guided first-invoice setup
> - Pay now button on invoices (card + ACH)
> - Automatic payment reminders
> - QuickBooks Online sync
> - Instant payouts
> - Mobile app redesign
> - Multi-currency invoices
> - Security audit fixes (6 high-severity findings)
>
> Reach estimates from product analytics are attached; effort estimates are from engineering.

## Output

## Prioritized backlog: raise 14-day activation (Q1 2027)
Framework: **RICE**, because the items are comparable features and we have reach data and effort estimates.

Scales: Reach = new businesses affected per quarter (of ~4,000 sign-ups) · Impact = 3 massive / 2 high / 1 medium / 0.5 low · Confidence = 80% (data) / 50% (estimate) · Effort = person-weeks.
Score = (Reach × Impact × Confidence) ÷ Effort.

| Rank | Item | Reach | Impact | Confidence | Effort | Score | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Guided first-invoice setup | 4,000 | 1 | 80% | 3 | **1,067** | Every new business sees it. Reach from sign-up analytics |
| 2 | Pay now button (card + ACH) | 2,400 | 3 | 80% | 6 | **960** | 60% of first invoices are paid by mailed check today; paying online should cut time to paid the most |
| 3 | Automatic payment reminders | 2,000 | 1 | 80% | 2 | **800** | Half of first invoices are overdue at day 14 |
| 4 | QuickBooks Online sync | ~1,200 | 2 | 50% | ~8 | **150** | Reach from a sign-up survey, not usage data |
| 5 | Instant payouts | ~800 | 1 | 50% | ~5 | **80** | Helps retention more than activation |
| 6 | Mobile app redesign | ~1,500 | 0.5 | 50% | ~12 | **31** | Little link to getting the first invoice paid |
| 7 | Multi-currency invoices | ~300 | 2 | 50% | ~10 | **30** | Only businesses with foreign clients |

`~` marks estimates; other values come from product analytics (last 2 quarters).
Example: Guided setup = (4,000 × 1 × 0.8) ÷ 3 = 1,066.7.

### Overrides
- **Security audit fixes** (~4 person-weeks): not scored. Required by Feb 28, 2027, so it goes first regardless of score.

### Recommendation
Capacity: 2 engineers × 13 weeks = 26 person-weeks. Keeping 6 unallocated for bugs and support (~23%) leaves **20 to plan**.

| | Effort | Running total |
|---|---|---|
| Security audit fixes (override) | 4 | 4 |
| 1. Guided first-invoice setup | 3 | 7 |
| 2. Pay now button | 6 | 13 |
| 3. Automatic payment reminders | 2 | 15 |
| **Cut line** | | |
| 4. QuickBooks Online sync | 8 | 23 (over capacity) |

- **Do now:** audit fixes, then items 1–3 (15 person-weeks).
- **Use the remaining 5 person-weeks for discovery on QuickBooks sync**, rather than skipping ahead to instant payouts: it ranks fourth, but its reach is only 50% confident, and validating it is the best preparation for Q2.
- **Defer:** instant payouts, mobile redesign and multi-currency.

### Assumptions to validate
- **Pay now impact (3):** drives the second-highest score. Check how many check-paying clients would pay online, e.g. with a "pay online" link test on 10% of invoices.
- **QuickBooks reach (~1,200):** from a survey. Validate with usage of the existing CSV export before committing in Q2.
- **Guided setup effort (3 weeks):** design is not started. Above ~3.3 weeks it scores below the Pay now button (3,200 ÷ 3.3 ≈ 970), so re-check the order once design is done.
