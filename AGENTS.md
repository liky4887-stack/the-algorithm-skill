# AGENTS.md — The Algorithm Skills Suite

When working in this repository or using its skills:

1. **Start at `skills/algorithm-engine/SKILL.md`** for multi-stage requests, whole-business audits, or end-to-end automated system design.
2. **Respect sequential order:** `incentive-bottleneck-check` -> `question-requirements` -> `delete-steps` -> `simplify-optimize` -> `accelerate-cycle-time` -> `automate-last`. Never jump directly to automation on an unsimplified process.
3. **Use bundled scripts directly** (Python 3 stdlib only): run `route_request.py`, `render_map.py`, `cash_velocity.py`, `cycle_time_audit.py`, and `readiness_gate.py` instead of estimating calculations mentally.
4. **Validate changes** after editing any skill:
   ```bash
   python3 scripts/validate_all.py
   ```
5. **Keep packages outside skill folders:** `.skill` archives belong in an external output directory (never inside `skills/*/`).
6. **Hard safety rules:**
   - Do not copy verbatim copyrighted chapters from *The Algorithm*.
   - Never delete legal/safety/privacy controls without expert verification.
   - Never enable Rung 4 autonomous execution without 5 consecutive accepted Rung 3 runs and explicit owner approval.
