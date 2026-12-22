---
name: metrics-tree
description: Build a metrics tree for a product: a North Star metric that captures the value customers get, broken down into the input metrics teams can move, with guardrail metrics that must not get worse. Use when the user wants to choose a North Star, decide what to measure, connect team goals to company goals, or find which metric explains a change.
---

# Metrics Tree

Map how customer value turns into business results, so every team can see which metric it moves and how that adds up to the North Star.

## When to use
- "What should our North Star metric be?", "build a metrics tree", "what should we measure?"
- Before setting OKRs: key results should come from input metrics in the tree
- A top-line metric moved and the user wants to find which input explains it

Use `okr-writer` next to turn input metrics into key results, and `experiment-design` to test whether an initiative moves one.

## Inputs
- **Product and business model** (required): who the customers are, how they get value, how the company makes money
- **Current metrics** and their values, if known
- **Teams** that will own parts of the tree
- **Known problems**: where customers drop off, churn, or complain

If values are unknown, build the structure first and mark values `[baseline: TBD]` with where to get them. Do not invent numbers.

## Definitions
- **North Star metric**: one number that rises when customers get more of the product's core value, and that predicts long-term revenue. Usually a count of valuable actions, e.g. "invoices paid through the product per week", not revenue or sign-ups.
- **Input metrics**: the 3–5 drivers that add up to the North Star, each one something a team can move within a quarter. They are often reach × frequency × depth, or a funnel (acquire → activate → engage → retain).
- **Guardrail metrics**: health measures that must stay within a limit while teams push inputs: quality, trust, cost, customer experience.

## Steps
1. **Name the core value** in one sentence: what customers get when the product works.
2. **Propose a North Star** and test it against these questions. Rewrite it if any answer is no:
   - Does it go up only when customers get value (not from spam, discounts or tricks)?
   - Does it lead revenue rather than lag it?
   - Can it be measured weekly, and can teams influence it?
   - Would the whole company understand it?
   Offer one alternative and say why the chosen one is better.
3. **Break it into input metrics.** Write the relationship as a formula where possible (e.g. North Star = active businesses × invoices per business × share paid through the product). Each input must be owned by a team and movable within a quarter.
4. **Go one level deeper** where it helps: each input into 2–3 sub-metrics that point to specific product areas.
5. **Add guardrails**: for each input, ask "how could we move this the wrong way?" and add a metric with a limit that would catch it.
6. **Check the tree**: inputs explain most of the North Star; no two inputs measure the same thing; every leaf has an owner and a data source; nothing in the tree is a task or launch.
7. **For a diagnosis question**, walk the tree top-down with the actual values, and point to the input that explains the change before suggesting causes.

## Output format
````
## Metrics tree: <product>
Core value: <one sentence>

### North Star
**<metric>**: <definition, time window> · Current: <value or TBD>
Why this one: <2–3 sentences> · Considered instead: <alternative, and why not>

### Tree
```mermaid
graph TD
  NS["North Star: ..."] --> I1["Input: ..."]
  NS --> I2["Input: ..."]
  I1 --> S1["Sub-metric: ..."]
```
Formula: <North Star = input × input × input, or a sum>

### Input metrics
| Metric | Definition | Current | Owner | Data source | Moved by |
|---|---|---|---|---|---|

### Guardrails
| Metric | Limit | Protects against |
|---|---|---|

### Gaps (missing data or instrumentation, and how to close them)
````

## Quality checklist
- [ ] The North Star measures customer value, not revenue, sign-ups or page views
- [ ] The North Star passes the four questions in step 2, and an alternative was considered
- [ ] 3–5 input metrics, each owned and movable within a quarter
- [ ] The relationship between inputs and the North Star is written as a formula where possible
- [ ] Every input that could be gamed has a guardrail with a limit
- [ ] Every metric has a definition and a data source; missing baselines are marked TBD
- [ ] No tasks or launches in the tree: only measures

## Next step
- Turn the input metrics into goals for the quarter: [okr-writer](../okr-writer/SKILL.md)

## Example
See [a worked example](../../examples/acme-invoicing/00-metrics-tree.md) for a fictional invoicing app, with the input and the finished output.
