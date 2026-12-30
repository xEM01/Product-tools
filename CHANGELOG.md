# Changelog

All notable changes to Product Tools are listed here. Versions follow [Semantic Versioning](https://semver.org/): a new skill is a minor version, a fix to an existing skill is a patch.

## [Unreleased]

### Added
- A PR/FAQ step in the Acme Invoicing example, pitching AI-written payment reminders. The AI eval plan is now step 5.

### Fixed
- The 0.1.0 link at the bottom of this changelog pointed to a release page that doesn't exist. It now opens the repository as it was at the 0.1.0 commit.

### Changed
- Every skill ends with a "Next step" section linking to the skill that usually follows, so the skills can be used as one workflow.
- The "Report a problem" issue form asks which version of the skill was used.
- Pull requests start from a template with a checklist: validation, README listings, changelog entry, no invented or confidential data.
- `scripts/validate.py` also checks every relative link in the Markdown files, so a renamed or deleted file can't leave broken links behind.

## [0.1.0] - 2026-12-21

First release: 12 skills, a worked example and repository checks.

### Skills
- **Strategy and goals:** [metrics-tree](skills/metrics-tree/SKILL.md), [okr-writer](skills/okr-writer/SKILL.md), [roadmap-builder](skills/roadmap-builder/SKILL.md), [prfaq-writer](skills/prfaq-writer/SKILL.md)
- **Discovery and decisions:** [user-research-synthesis](skills/user-research-synthesis/SKILL.md), [prioritization](skills/prioritization/SKILL.md), [experiment-design](skills/experiment-design/SKILL.md)
- **AI products:** [ai-feature-eval-plan](skills/ai-feature-eval-plan/SKILL.md)
- **Specs and delivery:** [prd-writer](skills/prd-writer/SKILL.md), [jira-ticket-writer](skills/jira-ticket-writer/SKILL.md), [confluence-to-project-plan](skills/confluence-to-project-plan/SKILL.md)
- **Communication:** [stakeholder-update](skills/stakeholder-update/SKILL.md)

### Examples
- [Acme Invoicing](examples/acme-invoicing/README.md): one fictional product taken from a metrics tree to prioritization, a roadmap and OKRs, plus an eval plan for an AI feature.

### Repository
- "Start here" guide in the README that matches common PM situations to skills.
- `scripts/validate.py`, run in CI on every push and pull request, checks each skill's name and description and that the README lists every skill.
- Issue forms for suggesting a skill and reporting a problem, and a [contributing guide](CONTRIBUTING.md).

[0.1.0]: https://github.com/xEM01/Product-tools/tree/04fcc43c08fd8f7ef5a4f283c393e7054e726dac
