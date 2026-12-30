# Product Tools

A public collection of agent skills for Product Managers: PRDs, roadmaps, prioritization, OKRs, metrics, AI feature evals, stakeholder updates, and more.

## Start here

New here? Read the [Acme Invoicing example](examples/acme-invoicing/README.md) to see what the skills produce, then pick the row that matches what you're doing:

| I'm… | Use, in order |
|---|---|
| Choosing what to measure | [metrics-tree](skills/metrics-tree/SKILL.md) → [okr-writer](skills/okr-writer/SKILL.md) |
| Planning a quarter | [prioritization](skills/prioritization/SKILL.md) → [roadmap-builder](skills/roadmap-builder/SKILL.md) → [okr-writer](skills/okr-writer/SKILL.md) |
| Pitching a new idea | [user-research-synthesis](skills/user-research-synthesis/SKILL.md) → [prfaq-writer](skills/prfaq-writer/SKILL.md) |
| Specifying a feature | [prd-writer](skills/prd-writer/SKILL.md) → [jira-ticket-writer](skills/jira-ticket-writer/SKILL.md) |
| Turning a long doc into a plan | [confluence-to-project-plan](skills/confluence-to-project-plan/SKILL.md) |
| Testing a change with users | [experiment-design](skills/experiment-design/SKILL.md) |
| Shipping an AI or LLM feature | [ai-feature-eval-plan](skills/ai-feature-eval-plan/SKILL.md) → [experiment-design](skills/experiment-design/SKILL.md) |
| Reporting progress | [stakeholder-update](skills/stakeholder-update/SKILL.md) |

## Structure

```
skills/
  <skill-name>/
    SKILL.md        # required: frontmatter + instructions
    references/     # optional: longer docs loaded on demand
    scripts/        # optional: helper scripts
    assets/         # optional: templates, examples
  _template/        # copy this to start a new skill
examples/           # worked examples: a skill's input and its finished output
docs/               # contributing and authoring guides
```

## Using a skill

Copy a folder from `skills/` into your agent's skills directory (for Claude: upload the folder as a skill, or place it in `.claude/skills/`).

## Skills

| Skill | Description |
|-------|-------------|
| [prd-writer](skills/prd-writer/SKILL.md) | Draft a PRD from a rough idea or notes |
| [prfaq-writer](skills/prfaq-writer/SKILL.md) | Write an Amazon-style working-backwards press release and FAQ for a new idea |
| [user-research-synthesis](skills/user-research-synthesis/SKILL.md) | Turn interviews and feedback into themes, quotes and opportunities |
| [prioritization](skills/prioritization/SKILL.md) | Rank a backlog with RICE, ICE, MoSCoW, Kano or value vs. effort |
| [roadmap-builder](skills/roadmap-builder/SKILL.md) | Turn goals and a backlog into a Now/Next/Later, quarterly or theme-based roadmap |
| [okr-writer](skills/okr-writer/SKILL.md) | Write or review OKRs with outcome-based, measurable key results |
| [metrics-tree](skills/metrics-tree/SKILL.md) | Choose a North Star metric and break it into input metrics and guardrails |
| [stakeholder-update](skills/stakeholder-update/SKILL.md) | Write a concise status update with progress, risks and asks |
| [experiment-design](skills/experiment-design/SKILL.md) | Plan an A/B test with hypothesis, metrics, sample size and decision rules |
| [ai-feature-eval-plan](skills/ai-feature-eval-plan/SKILL.md) | Plan how to judge an LLM feature: test set, scoring, launch bars per rollout stage and monitoring |
| [jira-ticket-writer](skills/jira-ticket-writer/SKILL.md) | Write clean Jira tickets with action items, testable acceptance criteria and measurables |
| [confluence-to-project-plan](skills/confluence-to-project-plan/SKILL.md) | Turn a long Confluence page into a phased project plan and an importable Jira backlog |

## Examples

[Acme Invoicing](examples/acme-invoicing/README.md) takes one fictional product through four skills in a row: [metrics tree](examples/acme-invoicing/00-metrics-tree.md) → [prioritization](examples/acme-invoicing/01-prioritization.md) → [roadmap](examples/acme-invoicing/02-roadmap.md) → [OKRs](examples/acme-invoicing/03-okrs.md), then pitches an AI feature for it and plans how to test and launch it: [PR/FAQ](examples/acme-invoicing/04-prfaq.md) → [AI eval plan](examples/acme-invoicing/05-ai-eval-plan.md).

## Contributing

This repo is public, but only the owner has write access. Suggestions are welcome via issues: use [Suggest a skill](https://github.com/xEM01/Product-tools/issues/new?template=suggest-a-skill.yml) or [Report a problem](https://github.com/xEM01/Product-tools/issues/new?template=report-a-problem.yml). Pull requests from forks may be reviewed at the owner's discretion. See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/authoring-skills.md](docs/authoring-skills.md).

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for what changed in each release.

## License

MIT
