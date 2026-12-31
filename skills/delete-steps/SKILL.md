---
name: delete-steps
description: "Execute Step 2 of The Algorithm: strip every possible step from a workflow, checkout, onboarding, approval, or service journey down to what the customer actually pays for. Runs the Customer-Pays-For-It test, Ignorant Robot test, Buyer-Segment discovery, Choice-Overload collapse, Boilerplate/Pro-Forma prefill stripping, Nastiest-Moment elimination, team step-deletion contests, and 3-Rule emergency improvisation guardrails. Use when the user asks: cut steps, simplify checkout/clicks, eliminate wasted tasks, remove choice overload, shorten forms/contracts, kill the worst part of the customer experience, or empower front-line emergency decisions (حذف الخطوات، تقليل النقرات، ازدحام الخيارات، إزالة أسوأ لحظة، تقليص العقود والنماذج)."
---

# Delete Every Possible Step (Step 2)

Do not optimize steps that should not exist. Financial pressure and aggressive targets (aim to cut up to **80%** of steps; expect to add back roughly **10%** to confirm you cut hard enough) force teams to challenge hidden assumptions instead of making timid tweaks.

## Workflow

Read [references/deletion-playbook.md](references/deletion-playbook.md) before cutting. Use [templates/step-cut-map.md](templates/step-cut-map.md) for the before/after artifact.

1. **Set an Outrageous Stretch Target**: Replace mild targets ("cut 15%") with forcing targets (e.g., `64 clicks -> 10 clicks`, `20x digital throughput`, `zero checkout wait`). Outrageous targets expose sacred-cow assumptions.
2. **Verify Real Buyer Segments First**: Before trimming a sales/product funnel, check data for who *actually* buys and how long they research (avoid designing the whole flow around a single assumed persona).
3. **List Every Step End-to-End**: Capture each action, click, approval, handoff, form field, and waiting point with its owner and time (mark inferred steps as `inferred`).
4. **Run the Ignorant Robot Test**: Imagine instructing a super-capable but completely ignorant robot on every hand movement, check, and message. Any step that feels tedious or redundant to spell out becomes a prime deletion candidate.
5. **Run the Customer-Pays-For-It Test**: Circle **only** steps the customer directly pays for or derives joy from. Mark all internal checks, re-verifications, duplicate entries, and administrative rituals as unpaid.
6. **Delete, Fold, or Hide**:
   - **Delete** duplicate, legacy, or defensive-boilerplate steps (separate statutory clauses from repetitive lawyer text; prefill known data from trusted APIs/records).
   - **Collapse Choice Overload**: Replace sprawling option trees with 2-3 curated core packages (fine-dining single-sheet menu vs. giant diner menu).
   - **Eliminate the Nastiest Moment**: Isolate the single most painful, awkward, or slow step (waiting for a check, repeating info, hunting for status) and design a zero-friction bypass.
   - **Hide Behind the Scenes**: If a legal or accounting step cannot be deleted, run it invisibly without delaying the customer.
7. **Apply the 3-Rule Emergency Guardrail** (for fast front-line decisions): Empower operators to skip slow approvals inside crises if the action (1) will not hurt or kill anyone, (2) does not break the law, and (3) will not cause catastrophic multi-million-dollar loss.
8. **Crowdsource Ongoing Cuts**: Run a short team step-elimination contest to catch legacy or duplicate steps invisible to leadership.

## Add-Back Rule

If you never have to reinstate any deleted step (~10% is a healthy benchmark), you did not cut aggressively enough. Track reinstated steps explicitly with evidence.

## Output Template

```markdown
## DELETE EVERY STEP: <process>

**Stretch Target:** <before -> aggressive target>
**Buyer Segments Verified:** <segments or note if N/A>

### The Biggest Cut
<Single step/cluster removed + impact on clicks, minutes, or cost>

### Before -> After
- Steps: <N_before> -> <N_after> (<pct>% cut)
- Unpaid steps remaining: <count> (hidden / legally required)
- Reinstated check: <steps to watch for add-back>

### The Nastiest Moment Eliminated
<Pain point removed or bypassed>

Next: simplify-optimize
Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
```
