---
name: roadmap-builder
description: Build a product roadmap (Now/Next/Later, quarterly, or theme-based) from goals, a backlog, and constraints, with each item tied to an outcome and a confidence level. Use when the user asks for a roadmap, wants to sequence initiatives over time, or needs a roadmap view for executives, the team, or customers.
---

# Roadmap Builder

Turn goals and a pile of candidate work into a roadmap that explains *why* things are sequenced the way they are, and stays honest about uncertainty further out.

## When to use
- "Build a roadmap for …", "turn this backlog into a roadmap", "what's our H1 plan?"
- Preparing a roadmap review for leadership, a planning offsite, or a customer-facing update
- Re-planning after a change in strategy, staffing, or a missed milestone

Use the `prioritization` skill first if the items have not been ranked yet; this skill sequences ranked work over time.

## Inputs
- **Goals or outcomes** the roadmap serves (required): OKRs, a North Star metric, or plain-language goals
- **Candidate items**: initiatives, features, bets, or a ranked backlog
- **Constraints**: team capacity, fixed dates (launches, contracts, compliance), dependencies between items
- **Audience**: executives, the delivery team, sales/customers. This changes the format and the level of detail
- **Horizon and format** if the user has a preference; otherwise choose using the table below

Ask for goals and audience if they are missing. Proceed with stated assumptions for everything else.

## Choosing a format
| Situation | Use |
|---|---|
| High uncertainty, product discovery, startup | **Now / Next / Later**: no dates beyond "Now" |
| Committed plan with capacity known | **Quarterly** (or monthly for "Now") |
| Strategy communication to executives | **Theme-based**: 3–5 themes, each with an outcome metric |
| External or customer-facing | **Now / Next / Later**, outcomes only, no internal names or dates |

## Steps
1. **Restate the goals** as 2–5 measurable outcomes. Every roadmap item must map to at least one; flag items that map to none.
2. **Group items into themes** (problem areas, not teams). Name each theme after the outcome it drives, e.g. "Reduce time to first value" rather than "Onboarding team".
3. **Sequence.** Place items using, in order: hard dates and commitments → dependencies → priority → capacity. Leave 20–30% capacity unallocated in the near term for bugs, interrupts, and learning.
4. **Set confidence by horizon.** Now = committed (scope and approximate date known); Next = planned (problem committed, solution open); Later = exploring (problem worth validating). Never give a date with more precision than the confidence supports.
5. **Make dependencies and risks explicit**: cross-team asks, technical prerequisites, open decisions, and what would move an item.
6. **Say what is not on the roadmap** and why. This prevents the "is X coming?" questions and shows the trade-offs.
7. **Tailor to the audience.** Executives: themes, outcomes, key risks, asks. Team: items, owners, dependencies. Customers: problems being solved, no internal commitments.

## Output format
```
## Roadmap: <product or area>, <horizon>
Audience: <who>  ·  Format: <Now/Next/Later | Quarterly | Themes> (because …)

### Goals
1. <outcome> — metric: <current → target>

### Roadmap
| Horizon | Theme | Item | Goal(s) | Confidence | Owner | Depends on |
|---|---|---|---|---|---|---|
| Now | … | … | 1 | Committed | … | … |
| Next | … | … | 2 | Planned | … | … |
| Later | … | … | 1, 3 | Exploring | … | … |

### Dependencies and risks
### Not on the roadmap (and why)
### Decisions and asks
### Assumptions (capacity, estimates, dates the plan relies on)
```
For a visual, offer a Mermaid `gantt` chart for quarterly roadmaps or a three-column board for Now / Next / Later.

## Quality checklist
- [ ] Every item maps to a stated goal; orphans are flagged, not hidden
- [ ] Themes are named after outcomes, not teams or features
- [ ] Date precision matches confidence: no exact dates in Next or Later
- [ ] Near-term capacity is not 100% allocated
- [ ] Hard dates and dependencies are visible
- [ ] "Not on the roadmap" is included
- [ ] The format and detail fit the audience; nothing internal in a customer-facing version

## Next step
- Set measurable goals for the first horizon: [okr-writer](../okr-writer/SKILL.md)
- Share the roadmap and its asks: [stakeholder-update](../stakeholder-update/SKILL.md)

## Example
See [a worked example](../../examples/acme-invoicing/02-roadmap.md) for a fictional invoicing app, with the input and the finished output.
