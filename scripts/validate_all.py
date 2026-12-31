#!/usr/bin/env python3
"""Validate all 12 skills in skills/ against Agent Skill rules (plus quick_validate.py if available)."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALLOWED_KEYS = {"name", "description"}
QUICK_VALIDATE = Path("/home/ubuntu/.manus/skills/skill-creator/scripts/quick_validate.py")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("Missing opening YAML frontmatter delimiter '---'")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError("Missing closing YAML frontmatter delimiter '---'")
    raw_fm, body = parts[0][4:], parts[1]
    data: dict[str, str] = {}
    for line in raw_fm.splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"Invalid frontmatter line: {line}")
        k, v = line.split(":", 1)
        key = k.strip()
        val = v.strip().strip('"').strip("'")
        data[key] = val
    return data, body


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 500:
        errors.append(f"{skill_dir.name}: SKILL.md exceeds 500 lines ({len(lines)})")

    try:
        fm, body = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"]

    unexpected = set(fm.keys()) - ALLOWED_KEYS
    if unexpected:
        errors.append(f"{skill_dir.name}: unexpected frontmatter keys {sorted(unexpected)}")
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter name '{name}' does not match folder")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{skill_dir.name}: invalid skill name '{name}'")
    if not desc or len(desc) > 1024:
        errors.append(f"{skill_dir.name}: description missing or >1024 chars ({len(desc)})")
    if "<" in desc or ">" in desc:
        errors.append(f"{skill_dir.name}: description must not contain angle brackets")
    if not body.strip():
        errors.append(f"{skill_dir.name}: empty SKILL.md body")

    # Check linked relative references/templates/scripts exist
    for match in re.findall(r"\]\(((?:references|templates|scripts)/[^)]+)\)", body):
        if not (skill_dir / match).is_file():
            errors.append(f"{skill_dir.name}: broken internal link '{match}'")

    # Check syntax of bundled Python scripts
    scripts_dir = skill_dir / "scripts"
    if scripts_dir.is_dir():
        for py in sorted(scripts_dir.glob("*.py")):
            res = subprocess.run(
                [sys.executable, "-m", "py_compile", str(py)],
                capture_output=True,
                text=True,
            )
            if res.returncode != 0:
                errors.append(f"{skill_dir.name}: syntax error in {py.name}: {res.stderr.strip()}")

    # Run official quick_validate.py if present in this environment
    if QUICK_VALIDATE.is_file():
        res = subprocess.run(
            [sys.executable, str(QUICK_VALIDATE), str(skill_dir)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            errors.append(f"{skill_dir.name}: quick_validate failed: {(res.stdout + res.stderr).strip()}")

    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"Error: skills directory not found: {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    all_errors: list[str] = []
    for sd in skill_dirs:
        errs = validate_skill(sd)
        if errs:
            print(f"[FAIL] {sd.name}")
            for e in errs:
                print(f"  - {e}")
            all_errors.extend(errs)
        else:
            print(f"[PASS] {sd.name}")

    print(f"\nSummary: {len(skill_dirs) - len({e.split(':')[0] for e in all_errors})}/{len(skill_dirs)} skills passed.")
    return 1 if all_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
