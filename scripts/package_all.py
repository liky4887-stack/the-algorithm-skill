#!/usr/bin/env python3
"""Package all skills in skills/ into .skill zip archives outside the repository."""

from __future__ import annotations

import argparse
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
OFFICIAL_PACKAGER = Path("/home/ubuntu/.manus/skills/skill-creator/scripts/package_skill.py")


def zip_skill_fallback(skill_dir: Path, out_dir: Path) -> Path:
    out_path = out_dir / f"{skill_dir.name}.skill"
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(skill_dir.rglob("*")):
            if file_path.is_file() and "__pycache__" not in file_path.parts and not file_path.name.endswith(".pyc"):
                arcname = file_path.relative_to(skill_dir)
                zf.write(file_path, arcname.as_posix())
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Package all skills into .skill archives.")
    parser.add_argument("--out-dir", default=str(ROOT.parent / "the-algorithm-packages"), help="Output directory outside repo")
    args = parser.parse_args()

    out_dir = Path(args.out_dir).resolve()
    if ROOT in out_dir.parents or out_dir == ROOT:
        raise SystemExit("Error: output directory must be outside the repository root to avoid polluting skill folders.")
    out_dir.mkdir(parents=True, exist_ok=True)

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    for sd in skill_dirs:
        out_path = out_dir / f"{sd.name}.skill"
        if out_path.exists():
            out_path.unlink()
        if OFFICIAL_PACKAGER.is_file():
            res = subprocess.run(
                [sys.executable, str(OFFICIAL_PACKAGER), str(sd), str(out_path)],
                capture_output=True,
                text=True,
            )
            if res.returncode != 0:
                print(f"[FAIL] {sd.name}: {(res.stdout + res.stderr).strip()}", file=sys.stderr)
                return 1
            print(f"[PACKAGED] {out_path}")
        else:
            out_path = zip_skill_fallback(sd, out_dir)
            print(f"[PACKAGED] {out_path}")

    print(f"\nPackaged {len(skill_dirs)} skills into {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
