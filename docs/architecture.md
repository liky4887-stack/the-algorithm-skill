# Architecture — The Algorithm Skills Suite

This suite translates *The Algorithm* (Jon McNeill, 2026) from a book into an executable multi-skill operating system.

## Design Goals

1. **Gate order rigorously:** Jumping from pain directly to AI/code creates rigid automated waste. `algorithm-engine` forces every process through earlier diagnostics before permitting `automate-last`.
2. **Progressive disclosure:** Each `SKILL.md` stays short and imperative. Detailed checklists, taxonomies, and templates live under `references/` and `templates/` so agents read only what they need.
3. **Deterministic math:** Ratios, wait-gap percentages, working-capital savings, request routing, and gate verdicts run through portable Python 3 stdlib scripts rather than LLM guesswork.
4. **Human safety & data governance:** Legal/safety rules trigger `EXPERT_CHECK`; unverified client-data runtimes mark automation `provisional: true`; Rung 4 autonomy requires 5 consecutive accepted Rung 3 runs plus explicit user approval.

## System Flow

```text
User Request (EN / AR)
        │
        ▼
┌───────────────────────────┐
│     algorithm-engine      │◄── route_request.py
│   (Master Orchestrator)   │
└─────────────┬─────────────┘
              │
              ▼
  Stage 0: incentive-bottleneck-check (runway, pileups, KPI alignment)
              │
              ▼
  Step 1:  question-requirements      (law/physics vs. habit/boilerplate)
              │
              ▼
  Step 2:  delete-steps               (80% cut, customer-pays test, choices)
              │
              ▼
  Step 3:  simplify-optimize          (anti-accretion, anti-Babel, cash_velocity.py)
              │
              ▼
  Step 4:  accelerate-cycle-time      (cycle vs touch, parallel, cycle_time_audit.py)
              │
              ▼
  Step 5:  automate-last              (readiness_gate.py, tent -> no-code -> SaaS)
              │
    ┌─────────┴──────────┐
    ▼                    ▼
radical-rethink    Automation Map (JSON / MD / HTML)
(if stretch fails)       │
                         ▼
   Cultural Loop: expand-product-experience
                  weekly-cadence (2–3 bottlenecks + Ninjas squads)
                  dogfood-audit (20% walk + YouTube Doctrine)
                  moat-survival-review (quarterly breakthrough decay)
```

## Inter-Skill Output Contract

Every specialist skill ends with a predictable handoff block:
- Concrete artifact / key numbers
- `Next: <recommended next skill or action>`
- `Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT`

This makes chaining across skills reliable whether executed inside Cue, Claude Code, Codex, or custom agent pipelines.
