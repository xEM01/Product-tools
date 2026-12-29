# Contributing

Thanks for your interest in Product Tools. This repo is public, but only the owner has write access, so the best way to help is an issue.

## Suggest a skill or report a problem

- **New skill:** open a [Suggest a skill](https://github.com/xEM01/Product-tools/issues/new?template=suggest-a-skill.yml) issue. Describe the PM task, when you'd use it and what a great result looks like.
- **Something wrong:** open a [Report a problem](https://github.com/xEM01/Product-tools/issues/new?template=report-a-problem.yml) issue with what you asked, what you got and what you expected. Remove anything confidential first.

## Pull requests

Pull requests from forks are welcome but reviewed at the owner's discretion. To make one easy to accept:

1. Open an issue first for a new skill, so we can agree on its scope before you write it.
2. Follow [docs/authoring-skills.md](docs/authoring-skills.md): start from `skills/_template`, keep `SKILL.md` concise and add the skill to the README table.
3. Run `python scripts/validate.py` and make sure it prints `OK`. CI runs the same check.
4. Keep one skill or one fix per pull request.

When you open a pull request, its description starts from a checklist covering these steps.

## What makes a good skill

- **One job, done well.** A skill that writes a PR/FAQ is better than one that "helps with product strategy".
- **A specific description.** The description decides when an agent uses the skill, so name the requests and situations that should trigger it.
- **A defined output.** Show the format of the deliverable, so results are consistent.
- **A quality checklist.** List what a good result must have, so the agent can check its own work.
- **No invented facts.** Skills should mark estimates and assumptions, and ask for missing inputs instead of making them up.

## License

By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
