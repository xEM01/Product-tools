#!/usr/bin/env python3
"""Check every skill folder and its listing in the README.

For each folder in skills/ (folders starting with "_" are skipped):
- SKILL.md exists and starts with frontmatter
- name matches the folder, is kebab-case and at most 64 characters
- description is present and at most 1024 characters
- the skill has a row in the README skills table

Also flags README rows that point to a skill folder that does not exist, and
relative links in any Markdown file that point to a file that does not exist.
Links inside code blocks, and files in folders starting with "_" (such as the
skill template, whose links are placeholders), are not checked.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
README = ROOT / "README.md"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
README_LINK_RE = re.compile(r"\(skills/([^/)]+)/SKILL\.md\)")
MD_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
CODE_BLOCK_RE = re.compile(r"^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", re.S | re.M)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    if not m:
        return None
    return {k.strip(): v.strip() for k, v in
            (line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)}


def broken_links():
    """Relative links in Markdown files that point to a missing file."""
    errors = []
    for f in sorted(ROOT.rglob("*.md")):
        rel = f.relative_to(ROOT)
        if any(part.startswith((".", "_")) for part in rel.parts[:-1]):
            continue
        text = INLINE_CODE_RE.sub("", CODE_BLOCK_RE.sub("", f.read_text()))
        for target in MD_LINK_RE.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                continue  # web, mail or same-page link
            path = target.split("#", 1)[0].split("?", 1)[0]
            if not (f.parent / path).exists():
                errors.append(f"{rel}: link to {target}, but that file does not exist")
    return errors


def main():
    errors = []
    skills = sorted(p.name for p in SKILLS.iterdir()
                    if p.is_dir() and not p.name.startswith("_"))

    for name in skills:
        f = SKILLS / name / "SKILL.md"
        if not f.exists():
            errors.append(f"{name}: missing SKILL.md")
            continue
        fm = frontmatter(f.read_text())
        if fm is None:
            errors.append(f"{name}: missing frontmatter")
            continue
        if fm.get("name", "") != name:
            errors.append(f"{name}: name must match folder")
        if not NAME_RE.match(name):
            errors.append(f"{name}: folder name must be kebab-case (a-z, 0-9, hyphens)")
        if len(name) > MAX_NAME:
            errors.append(f"{name}: name is {len(name)} characters, max {MAX_NAME}")
        description = fm.get("description", "")
        if not description:
            errors.append(f"{name}: missing description")
        elif len(description) > MAX_DESCRIPTION:
            errors.append(f"{name}: description is {len(description)} characters, "
                          f"max {MAX_DESCRIPTION}")

    listed = set(README_LINK_RE.findall(README.read_text()))
    for name in skills:
        if name not in listed:
            errors.append(f"{name}: not listed in the README skills table")
    for name in sorted(listed - set(skills)):
        errors.append(f"README: lists {name}, but skills/{name}/ does not exist")

    errors.extend(broken_links())

    print("\n".join(errors) or f"OK: {len(skills)} skills")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
