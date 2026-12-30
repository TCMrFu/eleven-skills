#!/usr/bin/env python3
"""Local validator for a skills directory (method adapted from OpenAI
skill-creator's scaffold+validate idea; written from scratch, no upstream code).

Checks per skill dir:
  ERROR: missing SKILL.md; frontmatter name != dirname; empty/too-short
         description; skill.yaml name mismatch; placeholder text left in.
  WARN : no frontmatter (legacy), no skill.yaml, description very long,
         scripts present (must be human-reviewed), risky patterns in scripts
         (network upload, credential words, destructive deletes, eval/exec,
         curl|sh, auto-download) -> flagged for review, not auto-fail.
Usage: validate_skills.py [skill_dir ...]   (default: all under $SKILLS_DIR or ./skills)
Exit 1 if any ERROR, else 0. Read-only: never modifies files, no network.
"""
import os, re, sys
from pathlib import Path

ROOT = Path(os.environ.get("SKILLS_DIR", Path.cwd() / "skills"))
RISKY = [
    (r"curl[^\n]*\|\s*(ba)?sh", "curl|sh"),
    (r"rm\s+-rf\s+[/~]", "rm -rf root/home"),
    (r"(api[_-]?key|secret|password|token)\s*=", "credential assignment"),
    (r"requests\.(post|put)|urllib.*urlopen.*data|fetch\([^)]*method:\s*['\"]POST", "network upload"),
    (r"\beval\(|\bexec\(", "eval/exec"),
    (r"npx\s+--yes|pip\s+install|npm\s+install\s+-g", "auto-install"),
    (r"shutil\.rmtree|os\.remove|unlink\(", "file deletion"),
]
SCRIPT_EXT = {".py", ".sh", ".ts", ".js", ".mjs", ".ps1"}

def frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    fm, key = {}, None
    for line in text[3:end].splitlines():
        m = re.match(r"^(\w[\w-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            val = m.group(2).strip()
            fm[key] = "" if val in (">-", ">", "|-", "|") else val.strip('"')
        elif key and line.startswith((" ", "\t")):
            fm[key] = (fm[key] + " " + line.strip()).strip()
    return fm

def check(d: Path):
    errs, warns = [], []
    skill_md = d / "SKILL.md"
    if not skill_md.exists():
        return [f"{d.name}: missing SKILL.md"], []
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    fm = frontmatter(text)
    if fm is None:
        warns.append(f"{d.name}: no YAML frontmatter (legacy format)")
    else:
        if fm.get("name") != d.name:
            errs.append(f"{d.name}: frontmatter name {fm.get('name')!r} != dirname")
        desc = fm.get("description", "")
        if len(desc) < 20:
            errs.append(f"{d.name}: description too short ({len(desc)} chars) - trigger unclear")
        if len(desc) > 600:
            warns.append(f"{d.name}: description very long ({len(desc)} chars)")
    if re.search(r"\[TODO\]|TODO:|Lorem ipsum|待填写|（占位）", text):
        errs.append(f"{d.name}: placeholder text left in SKILL.md")
    yaml_p = d / "skill.yaml"
    if not yaml_p.exists():
        warns.append(f"{d.name}: no skill.yaml")
    else:
        y = yaml_p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r'^name:\s*"?([^"\n]+)"?', y, re.M)
        if m and m.group(1).strip() != d.name:
            errs.append(f"{d.name}: skill.yaml name {m.group(1)!r} != dirname")
    scripts = [p for p in d.rglob("*") if p.suffix in SCRIPT_EXT and p.is_file()]
    if scripts:
        warns.append(f"{d.name}: {len(scripts)} script(s) - must be reviewed line-by-line before running: "
                     + ", ".join(str(p.relative_to(d)) for p in scripts[:6]))
        for p in scripts:
            body = p.read_text(encoding="utf-8", errors="replace")
            for pat, label in RISKY:
                if re.search(pat, body, re.I):
                    warns.append(f"{d.name}: RISKY pattern [{label}] in {p.relative_to(d)} - review before use")
    return errs, warns

def main():
    targets = [Path(a) for a in sys.argv[1:]] or sorted(p for p in ROOT.iterdir() if p.is_dir())
    all_errs, all_warns = [], []
    for d in targets:
        e, w = check(d)
        all_errs += e; all_warns += w
        print(f"{'FAIL' if e else 'ok  '} {d.name}" + (f"  ({len(w)} warn)" if w else ""))
    print("\n--- ERRORS ---"); print("\n".join(all_errs) or "(none)")
    print("\n--- WARNINGS (review, not fail) ---"); print("\n".join(all_warns) or "(none)")
    print(f"\n{len(targets)} skills checked, {len(all_errs)} errors, {len(all_warns)} warnings")
    return 1 if all_errs else 0

if __name__ == "__main__":
    sys.exit(main())
