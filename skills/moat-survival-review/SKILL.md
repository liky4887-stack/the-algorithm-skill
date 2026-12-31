---
name: moat-survival-review
description: "Run the continuous survival and moat review from The Algorithm ('What's Next'): evaluate whether your operating model possesses a differentiated business-model and speed moat capable of surviving technological wave shakeouts (e.g., AI/electrification consolidation), audit whether last year's breakthroughs have silently decayed into stale norms, benchmark speed/standardization/vertical-integration leverage, and schedule recurring Algorithm flywheel cycles. Use when the user asks: how do we build a lasting moat, will we survive the AI shakeout, are our old breakthroughs becoming outdated, or schedule a recurring Algorithm review (مراجعة الميزة التنافسية، البقاء في موجة الذكاء الاصطناعي، تجديد المعايير، دورة مراجعة الخوارزمية المستمرة)."
---

# Moat & Survival Review (Continuous Flywheel)

Major technology waves attract hundreds or thousands of entrants—and only a handful survive consolidation. Winning does not come from inventing the first cool gadget; it comes from pairing a **differentiated business model** with relentless **operating speed** that compounds every cycle.

## Workflow

Read [references/shakeout-and-flywheel.md](references/shakeout-and-flywheel.md) for historical shakeout patterns and the recurring Algorithm flywheel schedule.

1. **Test Your Wave-Shakeout Defensibility**: Score four core survival pillars honestly (`Strong / Weak / Missing`):
   - **Differentiated Business Model:** How do you price, distribute, or monetize structurally better than copycats?
   - **Standardization & Cost/Time Advantage:** How much faster or cheaper is your end-to-end delivery unit vs. incumbents?
   - **Control Over Critical Stack (Vertical Integration / Data):** Which scarce inputs, data loops, or distribution edges do you own vs. rent?
   - **Speed of Adaptation:** How fast can you kill yesterday's winning feature and replace it when customer reality shifts?
2. **Audit "Breakthrough Decay"**: List your proudest operational or product innovations from 12–24 months ago. Ask brutally: *"Has this turned into a stale norm, defensive rule, or bottleneck today?"* Flag top decay items to re-enter `question-requirements`.
3. **Evaluate Substitute / Choice Disruption**: Look at both risks—(a) someone builds it dramatically cheaper/faster via radical simplification, and (b) someone eliminates the customer's nastiest remaining friction (adding ease, delight, or smarter choice) while you cling to one rigid old formula.
4. **Lock the Continuous Algorithm Flywheel**: Schedule recurring re-entry loops across the suite:
   - **Weekly:** `weekly-cadence` (top 2–3 bottlenecks) + `dogfood-audit` (20% live walk)
   - **Monthly:** Check `automation-map/automation-map.json` + Rung 3 -> 4 promotion candidates (`runs.md`) + `cash_velocity.py`
   - **Quarterly:** Re-run `question-requirements` -> `delete-steps` on one core workflow + `moat-survival-review` to retire stale breakthroughs

## Output Template

```markdown
## MOAT & SURVIVAL REVIEW: <company / system>

| Pillar | Rating | Gap / Evidence |
| --- | --- | --- |
| Differentiated Business Model | | |
| Speed / Cost Advantage | | |
| Critical Stack / Data Control | | |
| Adaptation Velocity | | |

### Breakthroughs Decayed Into Stale Norms
- <12-24mo old rule/process now blocking growth>

### Continuous Flywheel Schedule (Draft — Approve Before Enabling)
- Weekly / Monthly / Quarterly triggers + owners

Next: question-requirements (on top decayed norm) or algorithm-engine (full refresh)
Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
```
