---
name: ai-feature-eval-plan
description: Plan how to evaluate an AI or LLM-powered feature before and after launch: what good output looks like, a test set, how each quality dimension is scored (code checks, human review, LLM as judge), the quality bar for each rollout stage, and what to monitor in production. Use when the user is building or shipping a feature that uses an LLM or agent, asks "how do we know it's good enough?", or needs launch criteria for an AI feature.
---

# AI Feature Eval Plan

Define, before launch, what "good enough to ship" means for an AI feature, and how the team will know it is still good after launch. Ordinary QA is not enough: the same input can give different outputs, quality is often a judgment, and failures can be rare but costly.

## When to use
- "How do we evaluate this LLM feature?", "what's our launch bar?", "write an eval plan"
- Before building: to agree with engineering, design and legal on what quality means
- Before a rollout stage, or after a model, prompt or tool change that could affect quality

Use `experiment-design` for the online A/B test once offline quality is good enough, and `prd-writer` for the rest of the feature spec.

## Inputs
- **The feature** (required): what users ask or do, what the AI produces or does, and who sees the result
- **Users and stakes**: who uses it, and what happens when it is wrong (an annoying answer, lost money, a legal or safety problem)
- **Product goal**: the user or business metric the feature should move
- **Examples**: real inputs, logs, support tickets or transcripts, and any outputs already judged good or bad
- **Constraints**: latency, cost per request, data that can't leave a region, human review capacity

If the stakes are unclear, ask: they set how strict every bar in the plan must be.

## Steps
1. **Define the task and the stakes.** Write what the feature must do in one sentence, and list the worst plausible failures with their impact (e.g. "states a wrong refund amount to a customer").
2. **Choose 3–6 quality dimensions**, each with a plain definition of pass and fail. Common ones:
   - **Correctness or task success**: did it give the right answer or finish the job?
   - **Groundedness**: is every claim supported by the source data, with nothing made up?
   - **Safety and policy**: no harmful, biased or off-policy output; refuses what it should
   - **Instruction and format**: follows the requested format, length, tone and language
   - **Helpfulness**: would the user find it useful, or have to redo it?
   - **Agent actions** (for agents): right tool, right arguments, no action taken without needed confirmation
3. **Build a test set** of real or realistic inputs, with an expected result or a rubric for each:
   - **Common cases** that reflect real usage (most of the set)
   - **Edge cases**: long, vague, multilingual or messy inputs, missing data
   - **Adversarial cases**: prompt injection, attempts to get off-policy output, sensitive topics
   - **Known past failures**, so they can't come back unnoticed
   Start with 50–200 cases; say how many per group and where they come from. Remove personal data.
4. **Pick a scoring method per dimension**, cheapest reliable first:
   - **Code checks** for anything exact: format, required fields, numbers matching the source, tool call arguments
   - **LLM as judge** for judgment calls at scale, with a written rubric. Check the judge against human labels on a sample (aim for 80%+ agreement) before trusting it
   - **Human review** for high-stakes dimensions and for checking the judge; say who reviews and how many cases
5. **Set the quality bar for each rollout stage.** Hard limits for the worst failures (e.g. "0 critical safety failures in the test set"), and minimum pass rates for the rest. Typical stages: internal use → small beta → percentage rollout → everyone.
6. **Plan the online measures**: the product metric from the inputs, user signals (thumbs up or down, edits, retries, abandonment, escalations to a human), plus latency and cost per request. Run an A/B test where possible.
7. **Plan production monitoring**: sample real traffic for regular review, alert thresholds, a way for users to report bad output, and who is on call.
8. **Set re-run rules**: run the full eval on every model, prompt, tool or data-source change, and add each new production failure to the test set.

## Output format
```
## Eval plan: <feature>
Task: <one sentence> · Users: <who> · Stakes: <low | medium | high> because <…>
Product goal: <metric, current → target>

### Worst failures
| Failure | Impact | Severity (critical / major / minor) |

### Quality dimensions
| Dimension | Pass means | Fail means | Scored by |

### Test set
| Group | Cases | Source | Example |

### Scoring
<for each method: rubric or checks, judge prompt summary, human reviewers and sample size, judge-vs-human agreement target>

### Launch bars
| Stage | Audience | Hard limits | Minimum pass rates | Online checks |

### Online measures and monitoring
<product metric, user signals, latency and cost limits, sampling cadence, alerts, owner>

### When to re-run
<triggers, and how new failures are added to the test set>

### Open questions and risks
```

## Quality checklist
- [ ] Stakes are stated, and the strictness of each bar matches them
- [ ] Every quality dimension has a clear definition of pass and fail
- [ ] The test set includes edge cases, adversarial cases and past failures, not only easy ones
- [ ] Each dimension uses the cheapest reliable scoring method, and any LLM judge is checked against human labels
- [ ] Critical failures have hard limits, not averages
- [ ] Launch bars are set per rollout stage, before results come in
- [ ] Production monitoring has owners, thresholds and a feedback loop into the test set
- [ ] No personal data in the test set; cost and latency limits are included

## Next step
- Once offline quality meets the bar, A/B test the feature with users: [experiment-design](../experiment-design/SKILL.md)

## Example
See [a worked example](../../examples/acme-invoicing/04-ai-eval-plan.md): an eval plan for AI-written payment reminders in a fictional invoicing app.
