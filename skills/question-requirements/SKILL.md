---
name: question-requirements
description: "Execute Step 1 of The Algorithm: trace every rule, policy, approval, regulation, supplier spec, contract clause, default setting, and 'impossible' belief to its real source and evidence. Separate true physics/statutory law from habits, defensive boilerplate, one-size-fits-all pricing/forms, and outdated assumptions. Produces a prioritized cut/challenge list and expert-verification queue. Use when the user asks: why do we do this, challenge our requirements, audit our rules/approvals/policies, bypass an 'impossible' constraint, examine one-size-fits-all pricing/forms, or prepare Step 1 before deleting steps (مراجعة المتطلبات، لماذا نفعل هذا، تحدي القواعد، فحص اللوائح والموافقات، قاعدة مقاس واحد للجميع)."
---

# Question Every Requirement (Step 1)

Every requirement shrinks the solution space. Organizations routinely turn yesterday's reasonable idea into today's "mandatory rule." Before deleting steps or designing automation, trace every constraint to the specific person, law, or physical limit behind it.

## Workflow

Read [references/requirement-classes.md](references/requirement-classes.md) before classifying rules, and use [templates/requirement-audit.md](templates/requirement-audit.md) when producing a shareable audit table.

1. **Frame the Process**: Record the customer outcome, current baseline number, and an aggressive stretch goal that incremental tweaking cannot reach.
2. **Inventory Every Constraint**: Sweep all categories—product specs, legal/contract clauses, HR/approval policies, supplier recommendations, tool defaults, pricing tiers, safety claims, and sales/ops habits. Leave nothing unexamined simply because "we always do it."
3. **Trace Each Rule to a Named Source**: Reject vague attributions ("legal says", "industry standard", "engineering policy"). Ask: *Which exact person, statute, contract clause, or physical equation requires this—and what data backs it up?*
4. **Classify & Assign Default Action**: Tag every rule using the classes in `references/requirement-classes.md` (`LAW`, `PHYSICS`, `SAFETY_HARD`, `CAUTION_LEGACY`, `SUPPLIER_PREF`, `ONE_SIZE_FITS_ALL`, `HABIT`, `IMPOSSIBLE_CLAIM`). Assign `KEEP`, `CHALLENGE_DATA`, `REFRAME`, `NEGOTIATE_EXCEPTION`, `EXPERT_CHECK`, or `DELETE`.
5. **Run Two Breakthrough Lenses**:
   - **One-Size-Fits-All Detector**: Flag any flat form, premium, approval, or checklist applied identically to wildly different risk profiles—it signals hidden waste and a data-precision opportunity.
   - **Impossible -> Unsolved Reframe**: Whenever a claim says "cannot be done," test whether changing the observation frame (e.g., observing the *pathway/behavior* instead of the *static state*, or substituting modern materials/methods) removes the barrier.
6. **Plan Strategic Exceptions**: For rigid external/regulatory rules, map the decision-maker's actual top priorities (jobs, safety, revenue, strategic goals) and structure an exception proposal that serves those priorities rather than arguing abstractly.
7. **Pick the Biggest Cut**: Highlight the single highest-leverage rule to remove or challenge first.

## Guardrails

- **Never delete protective rules on opinion**: Route statutory law, safety, health, privacy, and financial controls to `EXPERT_CHECK` with a specific verification question.
- **Keep experimentation safe**: Expect some bold challenges to fail; a controlled failure rate proves the team is testing the real boundary of what is possible.
- **Treat every "no" as a potential "yes"** until backed by current, first-principles evidence.

## Output Template

```markdown
## QUESTION EVERY REQUIREMENT: <process>

**Frame:** <goal> | Baseline: <x> | Stretch Goal: <y>

### The Biggest Cut
<Single rule with highest downstream waste removed + why>

### Requirements Traced
| Rule / Assumption | Named Source | Class | Evidence? | Action |
| --- | --- | --- | --- | --- |

### Check With an Expert
- <LAW / SAFETY_HARD / compliance rule + exact question to verify>

### Reframes / Exception Opportunities
- <Any one-size-fits-all or "impossible" assumption reframed>

Next: delete-steps
Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
```
