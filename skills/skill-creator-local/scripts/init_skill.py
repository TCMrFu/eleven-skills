#!/usr/bin/env python3
"""Scaffold a new custom skill (local adaptation of skill-creator method).
Usage: init_skill.py <kebab-name> "<description with trigger conditions>"
Creates $SKILLS_DIR/<name>/SKILL.md + skill.yaml (default ./skills).
Refuses to overwrite. No network, no keys.
"""
import os, re, sys
from pathlib import Path

ROOT = Path(os.environ.get("SKILLS_DIR", Path.cwd() / "skills"))

def main():
    if len(sys.argv) != 3:
        print(__doc__); return 2
    name, desc = sys.argv[1], sys.argv[2]
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        print("name must be kebab-case"); return 2
    if len(desc) < 20:
        print("description too short: state what it does + when to trigger"); return 2
    d = ROOT / name
    if d.exists():
        print(f"refusing to overwrite existing {d}"); return 1
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {desc}\n---\n\n# {name}\n\n"
        "## 什么时候用 / 不用\n\n## 流程\n\n## 质量门（交前自检）\n\n## 红线\n",
        encoding="utf-8")
    (d / "skill.yaml").write_text(
        f'name: "{name}"\ntitle: "{name}"\ndescription: "{desc}"\n'
        'category: "Custom"\ninclude_in_prompt: false\n', encoding="utf-8")
    print(f"created {d}\nnext: fill SKILL.md, then run validate_skills.py {d}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
