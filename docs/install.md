# Installation & Usage Guide

## 1. Local Validation

Requirements: Python 3.10+ (standard library only for all bundled skill scripts; PyYAML only if using external validator fallback—`scripts/validate_all.py` works with Python stdlib alone).

```bash
python3 scripts/validate_all.py
```

## 2. Install Into Cue

1. Package the 12 `.skill` archives into a directory outside the repository:
   ```bash
   python3 scripts/package_all.py --out-dir ../the-algorithm-packages
   ```
2. Import any desired `.skill` archive(s) (recommended: start with `algorithm-engine.skill` plus the specialist skills you need most, or import all 12 for full coverage).

## 3. Install Into Claude Code / Codex / Cursor

Copy or symlink the `skills/` folders into your agent's skills directory:

```bash
# Example for user-level skills directory
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

For workspace-scoped usage, clone this repository directly into your workspace and point your agent rules at `AGENTS.md` / `CLAUDE.md`.

## 4. Pushing to a Private GitHub Repository

Once you create an empty private GitHub repo (no README/license needed):

```bash
cd the-algorithm-skills
git remote add origin https://github.com/<your-user>/<your-private-repo>.git
git push -u origin main
```

Every push and pull request automatically runs `.github/workflows/validate.yml` to verify all 12 skills and scripts.
