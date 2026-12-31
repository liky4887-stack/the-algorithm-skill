---
name: simplify-optimize
description: "Execute Step 3 of The Algorithm: defeat process accretion and turn surviving steps into one clear, repeatable, low-variance standard. Includes sticky-note wall mapping, meeting hygiene, single-sentence aspirational goals (replacing bloated training manuals), structured defect taxonomies (fixing 'Babel' free text), field-SME source-fix protocols, station pitch/line balancing, economy of movement, cash-velocity calculations, and simplifier hiring criteria. Use when the user asks: simplify this process, shorten bloated training/SOPs, standardize messy free-text statuses, make work repeatable for new hires, balance workload across stations, or calculate working capital saved by shorter cycle times (تبسيط العمليات، تقليص التدريب، توحيد المصطلحات، معايير الجودة، حساب رأس المال العامل)."
---

# Simplify and Optimize (Step 3)

Run Step 3 only after deleting unnecessary steps (`delete-steps`). Complexity enters silently through **accretion**—hundreds of well-intentioned edge cases piling up into unreadable manuals, bloated onboarding, and inconsistent free-text reporting.

## Workflow

Read [references/simplification-tools.md](references/simplification-tools.md) for full frameworks and examples.

1. **Enforce Meeting Hygiene**: Before solving anything with a team, confirm every person in the room agrees on the **exact single goal**, then remove anyone only tangentially involved.
2. **Map Survivors Visually**: Put one sticky note/card per remaining step. Verify every step is either paid or legally hidden. Run the repeatable sequence end-to-end before locking layout, equipment, or code.
3. **Apply Innovation by Subtraction**: Challenge bloated training or SOPs with a steep reduction target (e.g., 30 days -> 2 hours -> 2 minutes). Ask whether rules can be replaced by **one single, non-numerical aspirational sentence** that empowers human judgment (e.g., a crisp quality/delight standard customers will repeat to others).
4. **Eliminate "Babel" Free Text**: Replace subjective local descriptions and fear-driven rework with a **shared taxonomy**: fixed status enums, numbered defect codes, and unambiguous pass/fail thresholds so global feedback loops become comparable and measurable.
5. **Fix Defects at the Source With Field SMEs**: Bring top front-line practitioners directly into the problem (not distant theorists). Solve recurring damage/errors upstream (prevention) instead of repairing them repeatedly downstream.
6. **Balance Stations & Economy of Movement**:
   - Split sequential workflows into clear "pitches" (stations), time each pitch, and staff proportionally to its real duration so work flows smoothly without pileups.
   - Choreograph tool placement, UI buttons, and hand/click movements *before* bolting stations down or freezing software layouts.
   - Consolidate fragmented point-to-point transport into regional hubs/batches where volume justifies it.
7. **Quantify Velocity of Cash Impact**: Run the portable calculator to turn cycle-time compression into working-capital relief:
   ```bash
   python3 "<skill-dir>/scripts/cash_velocity.py" --current-days 15 --target-days 5 --daily-cogs 10000
   ```
8. **Hire & Elevate Simplifiers**: Prioritize people who isolate the 1-2 levers that drive outcomes—relentlessly pursuing *better*, not perfection—because one radical simplification often unlocks a second bigger breakthrough.

## Output Template

```markdown
## SIMPLIFY & OPTIMIZE: <process>

### One-Sentence Standard / North Star
<Single memorable, human-centric standard replacing bloat>

### Standardized Workflow & Taxonomy
| Pitch / Stage | Owner | Target Time | Allowed Status / Code |
| --- | --- | --- | --- |

### Fixed at the Source
- <Recurring defect -> upstream prevention change>

### Cash Velocity Impact
- Working capital freed: <output from cash_velocity.py>

Next: accelerate-cycle-time
Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
```
