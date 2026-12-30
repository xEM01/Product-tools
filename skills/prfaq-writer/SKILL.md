---
name: prfaq-writer
description: Write an Amazon-style "working backwards" PR/FAQ for a new product, feature, or initiative: a one-page future press release plus external (customer) and internal (stakeholder) FAQs. Use when the user wants to pitch or pressure-test an idea, align a team on the customer problem before building, or turn a rough concept into a decision document.
---

# PR/FAQ Writer

Work backwards from the customer: write the press release you would publish on launch day, then answer the hard questions customers and leadership would ask. The goal is a document that makes a weak idea obvious early, and a strong idea easy to approve.

## When to use
- "Write a PR/FAQ for …", "working backwards doc", "help me pitch this idea"
- Before a PRD: to agree on the customer, the problem, and why it matters
- Pressure-testing a concept before a planning review or funding decision

Use `prd-writer` after the PR/FAQ is approved, to specify how the product will be built.

## Inputs
- **The idea** (required): even one sentence is enough to start
- **Target customer** and the problem they have today
- **Evidence**: research, data, support tickets, quotes (use `user-research-synthesis` output if available)
- **Business context**: why us, why now, constraints, rough cost or team size
- **Audience** for the document (team, leadership, investors)

If the customer or the problem is unclear, ask before drafting: everything else depends on them.

## Steps
1. **Pin down the customer and the problem** in one sentence each. If you cannot, stop and ask; do not invent a market.
2. **Write the press release** (one page max, launch-day voice, no jargon):
   - **Headline**: product name plus the customer benefit, in under 15 words
   - **Subheading**: who it is for and what they get
   - **Summary paragraph**: city, launch date, what it is, the main benefit
   - **Problem**: the customer's pain today, in their terms
   - **Solution**: how the product removes that pain; describe the experience, not the technology
   - **Leader quote**: why the company built it
   - **How it works**: the getting-started path, in 2–3 sentences
   - **Customer quote**: a believable, specific customer describing the outcome. Label it as hypothetical
   - **Call to action**: where to go and how to start
3. **Write the external FAQ** (5–8 questions customers would ask): price, availability, how it differs from alternatives, data and privacy, what it does not do.
4. **Write the internal FAQ** (8–12 questions leadership would ask), covering:
   - **Customer**: How many customers have this problem, and how do we know?
   - **Value**: What will customers do differently? Which metric moves, and by how much?
   - **Economics**: Revenue or cost impact, pricing logic, rough build and run cost
   - **Feasibility**: Hardest technical, legal, or operational problems; dependencies
   - **Risks**: What would make this fail? What must be true for it to work?
   - **Alternatives**: Why not build less, buy, partner, or do nothing?
   - **Decision**: What exactly are we asking approval for (team, time, budget, next milestone)?
5. **Mark evidence vs. assumption.** Tag each claim with its source, or `[assumption]`. List the riskiest assumptions and how to test each cheaply.
6. **Edit hard.** Cut adjectives, remove internal jargon and team names from the press release, and make sure a customer would understand every sentence.

## Output format
```
# <Product name>: PR/FAQ
Status: Draft · Author: <name> · Date: <date>

## Press release
### <Headline>
#### <Subheading>
<Summary> · <Problem> · <Solution> · <Leader quote> · <How it works> · <Customer quote (hypothetical)> · <Call to action>

## External FAQ
**Q:** … **A:** …

## Internal FAQ
**Q:** … **A:** …

## Riskiest assumptions
| Assumption | Why it matters | Cheapest test |

## Ask
<the decision requested, with team, time, budget and next milestone>
```

## Quality checklist
- [ ] The customer and the problem are each stated in one sentence
- [ ] The press release fits on one page and reads as customer-facing: no internal jargon or team names
- [ ] Benefits are described as outcomes, not features or technology
- [ ] Quotes are specific and labeled as hypothetical
- [ ] The internal FAQ includes the uncomfortable questions: risks, cost, why not do nothing
- [ ] Claims are tagged as evidence or assumption, and the riskiest assumptions have a test
- [ ] The document ends with a clear ask

## Next step
- Once the idea is approved, specify how to build it: [prd-writer](../prd-writer/SKILL.md)

## Example
See [a worked example](../../examples/acme-invoicing/04-prfaq.md): a PR/FAQ for AI-written payment reminders in a fictional invoicing app.
