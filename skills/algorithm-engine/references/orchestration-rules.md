# Orchestration Rules & Multi-Skill Handoff

## Table of Contents
1. Shared Process Frame Contract
2. Gate Blocking Matrix
3. Verdicts & Ranking Rules
4. Cultural Operating Loop
5. Automation Readiness Statuses

## 1. Shared Process Frame Contract

When chaining multiple skills on one process or business, carry this concise frame verbatim from step to step so nothing gets lost or re-asked:

```yaml
process_name: "<short name>"
customer_outcome: "<what the customer pays for, in plain language>"
baseline_metric: "<current time, clicks, cost, error rate, or runway>"
stretch_goal: "<aggressive target tuning alone cannot hit>"
hard_constraints:
  - "<law / safety / physics / cash cap>"
data_sensitivity: "none | internal | client_pii | health | financial_payment"
ai_processor_approved: "yes | no | unknown"
```

## 2. Gate Blocking Matrix

| Requested Action | Prerequisite Missing | Required Reroute |
| --- | --- | --- |
| Build AI agent / code / robot | Rules unverified or steps uncut | `question-requirements` -> `delete-steps` |
| Automate manual workflow | Never run manually to stable SOP | `automate-last` (verdict: `HAND_RUN_FIRST`) |
| Speed up slow process | Unpaid/duplicate steps still inside | `delete-steps` |
| Add automation to sales funnel | Leads piling up with no follow-up | `incentive-bottleneck-check` |
| Push harder on failing budget cap | Optimization hits diminishing returns | `radical-rethink` |
| Promote Rung 3 skill -> Rung 4 auto | Fewer than 5 accepted logged runs | Keep at Rung 3 until 5/5 runs pass |

## 3. Verdicts & Ranking Rules

- **DELETE**: Job serves no real customer outcome, duplicates another system, or enforces an obsolete rule. Stop it first before automating anything else.
- **AUTOMATE**: Survived Steps 1-4 and has verified repeatability. Specify `target_rung` (default `3`, triggered skill; `4` only after 5 accepted runs + explicit yes).
- **HAND_RUN_FIRST**: Valuable job, but steps/edge cases/vocabulary are still unstable. Execute manually with checklists and logs until repeatable.
- **KEEP_BY_HAND**: Stable, but automation adds review overhead, loses high-value human trust, or yields negligible ROI.

**Ranking order inside Automation Map:**
1. Unconditional `DELETE`
2. Provisional `DELETE`
3. Unconditional `AUTOMATE` (highest weekly hours reclaimed first)
4. Provisional `AUTOMATE` (separate hours-back subtotal; do NOT build yet)
5. `HAND_RUN_FIRST`
6. `KEEP_BY_HAND`

## 4. Cultural Operating Loop (Post-Map Survival)

An automated system decays without three recurring feedback loops:
- **Customer-Lens Loop (`expand-product-experience`)**: Quarterly review of adjacent pain points around the core product to remove friction or launch recurring value.
- **Urgency Loop (`weekly-cadence`)**: Weekly 30-60 minute problem-solving review on only the top 2-3 metrics/constraints, with one owner per problem.
- **Reality Loop (`dogfood-audit`)**: Weekly firsthand walk (20% rule) across live customer touchpoints and competitors to catch silent decay before metrics slip.

## 5. Automation Readiness Statuses

If multiple statuses apply, pick the highest-priority one in this order:
1. `BLOCKED` — Prerequisite step missing, safety/legal blocker unresolved, or missing critical access.
2. `NEEDS_CONTEXT` — Waiting for one specific user answer, baseline number, or file.
3. `DONE_WITH_CONCERNS` — Completed, but one or more verdicts are `provisional: true` or rely on estimates.
4. `DONE` — All gates checked, artifacts validated, next action clear.
