---
name: okr-writer
description: Write or review OKRs (Objectives and Key Results) for a team, product, or company: qualitative objectives with measurable, outcome-based key results that have a baseline, a target, and an owner. Use when the user is planning a quarter or half, turning a strategy into goals, or wants feedback on draft OKRs.
---

# OKR Writer

Turn a strategy, a set of priorities, or a rough draft into OKRs that describe the outcomes a team will achieve, not the work it will do.

## When to use
- "Write our Q1 OKRs", "turn this strategy into OKRs", "set goals for the team"
- "Review these OKRs", "are these good key results?"
- After a roadmap or strategy is agreed, to define how success will be measured

Choose key results from the metrics the team can actually move (input metrics from `metrics-tree`), and use `roadmap-builder` to plan the initiatives that will move them.

## Inputs
- **Strategy or priorities** for the period (required): company goals, product strategy, or the problems to solve
- **Scope and period**: which team or product, which quarter or half
- **Current metrics**: baselines for anything that might become a key result
- **Draft OKRs** if the user wants a review instead of a first draft
- **Committed vs. aspirational**: whether the team is expected to hit 100%, or ~70% is a good result

If baselines are missing, write the key result with `[baseline: TBD]` and list how to get each one. Do not invent numbers.

## Definitions
- **Objective**: a qualitative, inspiring statement of what to achieve and why it matters. No numbers.
- **Key result**: a measurable outcome that shows the objective was achieved. Format: *metric* from *baseline* to *target* by *date*.
- **Initiative**: work the team does to move a key result (a feature, a launch, a campaign). Initiatives are **not** key results.

## Steps
1. **Restate the strategy** in 2–3 sentences: what matters most this period, and why.
2. **Write 1–3 objectives.** Each should be meaningful to the team, understandable without context, and achievable within the period. Fewer is better.
3. **Write 2–4 key results per objective.** Each must be:
   - **An outcome, not an output**: "Activation rate from 32% to 40%", not "Launch new onboarding"
   - **Measurable**: a metric that exists, or can be instrumented early in the period
   - **Baselined**: current value stated, or marked `[baseline: TBD]`
   - **Owned**: one accountable person or team
   - **Balanced**: pair growth metrics with a quality or health guardrail (e.g. activation up *while* support tickets per new user stay flat)
4. **Test each key result**: "If we hit this, have we achieved the objective?" and "Could we hit this while failing the objective?" Rewrite any that fail.
5. **List initiatives separately** under each objective: the bets expected to move the key results, so the plan is visible without polluting the KRs.
6. **Mark committed vs. aspirational** for each objective, and say what score counts as success.
7. **When reviewing a draft**, go through each objective and KR, name the problem (output instead of outcome, no baseline, not measurable, too many, sandbagged, no guardrail), and give a rewritten version.

## Output format
```
## OKRs: <team or product>, <period>
Strategy: <2–3 sentences>

### Objective 1: <qualitative statement>  (Committed | Aspirational)
| # | Key result | Baseline | Target | Owner | Data source |
|---|---|---|---|---|---|
| KR1 | <metric> | <value or TBD> | <value> | <who> | <dashboard, query, survey> |

Initiatives: <bets expected to move these KRs>

### Objective 2: …

### Baselines to establish
### Risks and dependencies
### How we will track (cadence, where progress is reported, scoring scale)
```
For a review, add a table before the rewritten OKRs:
```
| Original | Problem | Rewrite |
```

## Quality checklist
- [ ] 1–3 objectives, each with 2–4 key results
- [ ] Objectives are qualitative; key results are numeric
- [ ] Every key result is an outcome, not a task or launch
- [ ] Every key result has a baseline (or TBD with a plan), a target, an owner and a data source
- [ ] Growth key results are paired with a guardrail where gaming is possible
- [ ] Initiatives are listed separately from key results
- [ ] Committed vs. aspirational is stated, with what counts as success
- [ ] No invented numbers: estimates are marked as estimates

## Next step
- Report progress against the key results: [stakeholder-update](../stakeholder-update/SKILL.md)

## Example
See [a worked example](../../examples/acme-invoicing/03-okrs.md) for a fictional invoicing app, with the input and the finished output.
