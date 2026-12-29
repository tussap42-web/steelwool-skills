#!/usr/bin/env python3
"""Zero-dependency validator for SteelWool SKILL.md cross-agent portability."""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    if os.path.exists(os.path.join(ROOT, "SKILL.md")):
        fail("Root SKILL.md must not exist (breaks multi-skill discovery).")

    if not os.path.isdir(SKILLS_DIR):
        fail(f"Missing skills directory: {SKILLS_DIR}")

    entries = sorted(
        d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d))
    )
    if not entries:
        fail("No skill directories found under skills/.")

    for name in entries:
        skill_path = os.path.join(SKILLS_DIR, name, "SKILL.md")
        if not os.path.isfile(skill_path):
            fail(f"Missing SKILL.md in skills/{name}/")

        text = open(skill_path, encoding="utf-8").read()
        match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
        if not match:
            fail(f"{name}: missing valid YAML frontmatter delimiters")

        fm_raw, body = match.group(1), match.group(2)
        meta = {}
        for line in fm_raw.splitlines():
            if not line.strip():
                continue
            if ":" not in line:
                fail(f"{name}: invalid frontmatter line (multi-line YAML not allowed): {line!r}")
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip()
            if k == "description":
                if not (v.startswith('"') and v.endswith('"')):
                    fail(f"{name}: description must be a single-line double-quoted string")
                try:
                    v = json.loads(v)
                except json.JSONDecodeError as exc:
                    fail(f"{name}: invalid quoted description string: {exc}")
            meta[k] = v

        if meta.get("name") != name:
            fail(f"{name}: frontmatter name {meta.get('name')!r} != directory name {name!r}")
        if not re.fullmatch(r"[a-z0-9-]+", name):
            fail(f"{name}: skill name must be lowercase hyphenated")

        desc = meta.get("description", "")
        if not (60 <= len(desc) <= 600):
            fail(f"{name}: description length {len(desc)} out of bounds (60..600)")

        lines = len(text.splitlines())
        if lines > 80:
            fail(f"{name}: SKILL.md too long ({lines} lines > 80 line budget)")
        if not body.strip():
            fail(f"{name}: empty SKILL.md body")

        print(f"PASS  {name:<18} ({lines:>2} lines, {len(text.split()):>3} words, desc={len(desc)} chars)")

    print(f"\nAll {len(entries)} skills passed cross-agent portability validation.")


if __name__ == "__main__":
    main()
