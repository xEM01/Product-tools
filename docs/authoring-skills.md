# Authoring skills

1. Copy `skills/_template` to `skills/<kebab-case-name>`.
2. Edit `SKILL.md`: `name` must match the folder; the `description` decides when the skill triggers, so be specific.
3. Keep SKILL.md concise; move long material to `references/`.
4. Add the skill to the table in the root README.
5. Run `python scripts/validate.py` before committing. It checks that:
   - `name` matches the folder, is kebab-case and at most 64 characters
   - `description` is present and at most 1024 characters
   - every skill is listed in the README table, and every README row points to a real skill
   - every relative link in a Markdown file points to a file that exists (links in code blocks and in `skills/_template` are not checked)

   CI runs the same script on every push and pull request.
