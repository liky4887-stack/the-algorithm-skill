# CLAUDE.md

Follow [AGENTS.md](AGENTS.md) and start orchestration from [skills/algorithm-engine/SKILL.md](skills/algorithm-engine/SKILL.md).

## Quick Checks
- Validate all 12 skills: `python3 scripts/validate_all.py`
- Package `.skill` archives outside the repo: `python3 scripts/package_all.py --out-dir ../the-algorithm-packages`
- Keep skill frontmatter concise (`name` + `description` only), keep `SKILL.md` under 500 lines, and place deep reference guides in `references/` and templates in `templates/`.
