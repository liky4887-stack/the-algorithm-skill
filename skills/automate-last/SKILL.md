---
name: automate-last
description: "Execute Step 5 of The Algorithm: gate automation strictly until Steps 1-4 are verified, prevent premature robotics/software ('Alien Dreadnought' trap), run the manual-first tent & low-tech visual control ('Fisher-Price') protocol, apply gamified scorecards, progress up the Manual to No-Code to SaaS to Autonomous Agent ladder, and generate Agent Blueprints with Rung 1-4 readiness tracking. Use when the user asks: automate this process, am I ready to automate, build an AI agent blueprint, design an automation workflow, replace manual spreadsheets with software, or avoid premature automation (الأتمتة أخيراً، هل العملية جاهزة للأتمتة، بناء مخطط وكيل ذكي، سلم الأتمتة، منع الأتمتة المبكرة)."
---

# Automate Last (Step 5)

**Mandatory Gate:** Automation permanently cements whatever process sits underneath it. Coding or deploying robots before finishing Steps 1-4 is like pouring a house foundation before finishing the blueprint—rigid, expensive, and painfully hard to undo. Always hold builders back until the simplified human version runs cleanly.

## Workflow

Read [references/automation-ladder.md](references/automation-ladder.md) before approving automation. Copy [templates/BLUEPRINT.md](templates/BLUEPRINT.md) when drafting an agent/automation specification.

1. **Run the Deterministic Readiness Gate**:
   ```bash
   python3 "<skill-dir>/scripts/readiness_gate.py" --requirements-questioned --steps-deleted --simplified --cycle-stable --data-authorized --runway-days 45 --rung3-accepted-runs 0
   ```
   Pass actual booleans/flags representing verified evidence (omit any flag that is unverified). Respect the verdict strictly:
   - Any missing Step 1-4 gate -> `HAND_RUN_FIRST` (or route back to the earliest failed skill).
   - Unverified client/sensitive data permission -> `provisional: true`; block build until cleared.
   - Adjusted cash runway `< 30 days` -> survival mode; freeze heavy software builds, use manual/no-code only.
   - Fewer than **5 consecutive accepted Rung 3 runs** -> block promotion to Rung 4 (autonomous).
2. **Execute the Manual-First "Tent" Protocol** (for any unproven workflow):
   - Run the complete workflow by hand first with low-cost tools (forms, spreadsheets, checklists, direct human sync) so human feedback loops catch every edge case before locking code.
   - Prototype concierge support at the bottleneck (bringing parts/inputs directly to the operator) before investing in rigid conveyors or APIs.
3. **Apply Low-Tech Visual Control ("Fisher-Price" First)**:
   - Before buying sensors, complex dashboards, or custom ERP modules, establish physical or flat-table visual control (clear status tags, color codes, daily snapshots, visible queues) so anyone can see bottlenecks at a glance.
4. **Drive Early Throughput With Gamified Scorecards**:
   - Pair simple manual work with weighted job points, transparent leaderboards, and team draft momentum to unlock output before software arrives.
5. **Climb the Build Ladder (One Rung at a Time)**:
   - **Stage A (Manual / Paper / Spreadsheets):** Prove demand, rules, and exceptions for weeks or months.
   - **Stage B (No-Code Glue):** Connect proven inputs/outputs with lightweight workflow glue (webhooks, form-to-sheet, Zapier-class tools).
   - **Stage C (Dedicated Software / SaaS / Custom Code):** Invest in durable engineering *only after* the process refuses to break at scale.
   - **4-Rung Agent Ladder:** Rung 1 (manual) -> Rung 2 (written SOP/blueprint) -> Rung 3 (triggered human-in-the-loop skill) -> Rung 4 (autonomous scheduled/event agent after 5 consecutive accepted runs + explicit approval).
6. **Draft the Blueprint**: Save `agents/<slug>/BLUEPRINT.md` from [templates/BLUEPRINT.md](templates/BLUEPRINT.md) and start `agents/<slug>/runs.md` to track Rung 3 acceptance runs. Keep outward actions (sending messages, spending money, publishing, deleting data) behind explicit human approval.

## Output Template

```markdown
## AUTOMATE LAST: <workflow>

- **Gate Verdict:** <AUTOMATE | HAND_RUN_FIRST | KEEP_BY_HAND | DELETE> (provisional: <true/false>)
- **Target Rung:** <1 | 2 | 3 | 4>
- **Build Layer:** <Manual | No-Code Glue | Custom Software / Agent>
- **Blocking Gaps:** <earliest missing gate or data/runway constraint>
- **Blueprint:** <path if drafted>
- **Promotion Rule:** 5 consecutive accepted Rung 3 runs logged before Rung 4 activation

Next: <earliest missing skill | weekly-cadence | dogfood-audit>
Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
```
