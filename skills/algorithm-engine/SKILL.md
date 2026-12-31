---
name: algorithm-engine
description: "Master orchestrator for The Algorithm operating system (distilled from Jon McNeill's The Algorithm): runs any business, team, or workflow through the five sequential steps (question requirements, delete steps, simplify/optimize, accelerate cycle time, automate last), radical rethinking, incentive/bottleneck diagnostics, and three cultural engines (expand product experience, weekly cadence, dogfooding) to produce a verified Automation Map and fully automated system plan. Use when the user asks to: audit my business, build an automated system, run the full algorithm, decide what to automate, create an automation map, optimize operations end to end, or route a business bottleneck to the right skill (تدقيق شركتي، أتمتة نظام كامل، خريطة الأتمتة، تطبيق الخوارزمية)."
---

# Algorithm Engine (Master Orchestrator)

Run any business, product, or workflow through the complete operating system before building automation. Sequence is mandatory: a deleted rule deletes its steps, a deleted step needs no simplification, a simplified process exposes waiting time, and only a proven, fast process earns automation.

## Quick Start

1. Inspect the working directory for existing state: `automation-map/automation-map.json`, `ops-reviews/`, `agents/*/BLUEPRINT.md`, `agents/*/runs.md`.
2. Classify the request into **full-business audit**, **single-process pipeline**, **system-automation build**, or **specialist routing**. Optionally run:
   ```bash
   python3 "<skill-dir>/scripts/route_request.py" "<user request text>"
   ```
3. Announce the active stage in one line. Ask one focused question at a time when missing data; put your recommended answer first with a brief reason.
4. Load and execute the matching specialist skills in strict order (see table below). Never skip an earlier step to jump straight to automation.

## Full Operating System Map

| Stage | Skill | Core Question |
| --- | --- | --- |
| 0. Diagnostic | `incentive-bottleneck-check` | Where is work/inventory piling up, and do incentives cause the drop-off? |
| 1. Step 1 | `question-requirements` | Which rules are law/physics vs. habit, boilerplate, or unverified norms? |
| 2. Step 2 | `delete-steps` | Which steps does the customer actually pay for? Cut the rest aggressively. |
| 3. Step 3 | `simplify-optimize` | How do survivors become one clear, repeatable, low-variance standard? |
| 4. Step 4 | `accelerate-cycle-time` | What is cycle time vs. touch time, and where does work wait between touches? |
| 5. Step 5 | `automate-last` | Has this workflow earned automation, and which rung (1-4) applies? |
| Loop A. Reset | `radical-rethink` | When optimizing the old model still misses the stretch goal, what replaces it? |
| Culture 1 | `expand-product-experience` | What is the customer's entire end-to-end journey, and where is recurring value? |
| Culture 2 | `weekly-cadence` | Which 2-3 critical bottlenecks get weekly executive problem-solving & ownership? |
| Culture 3 | `dogfood-audit` | What breaks when you experience your own product and competitors firsthand? |
| Evolution | `moat-survival-review` | Have yesterday's breakthroughs decayed into outdated norms? |

## Non-Negotiable Rules

1. **Earlier steps first**: Block requests to speed up an uncut process or automate an unsimplified process. Route backward to the earliest failed gate.
2. **Evidence over invention**: Read provided files, exports, logs, or URLs first. Ask once for missing metrics; label any estimate explicitly as `estimate`.
3. **Protect hard boundaries**: Never delete statutory law, physics, safety, health, privacy, or financial-control rules without qualified verification.
4. **Client/sensitive data check**: Before assigning `AUTOMATE` to any job handling customer, patient, staff, or payment records, verify that the target AI/runtime is authorized to process that data. If unknown, mark `provisional: true` and block build until cleared.
5. **Human approval on outward actions**: Never send messages, publish content, charge/pay money, delete records, book commitments, or activate autonomous schedules without explicit user approval.
6. **4-Rung Automation Ladder**:
   - Rung 1: Manual execution (learn every move and edge case)
   - Rung 2: Written standard / checklist / blueprint
   - Rung 3: Triggered skill/workflow (human invokes and reviews every output)
   - Rung 4: Autonomous scheduled/event agent (requires at least 5 consecutive accepted Rung 3 runs logged, fresh gate pass, and explicit approval)

## Execution Workflows

### Mode A: Whole-Business Audit & Automated System Blueprint
1. Read [references/orchestration-rules.md](references/orchestration-rules.md) and [references/automation-map-schema.md](references/automation-map-schema.md).
2. Run Stage 0 (`incentive-bottleneck-check`) to check runway (`cash_days - payable_days`), backlogs, and incentive alignment.
3. Inventory every recurring job (owner, frequency, hours/week, core paid output vs. internal overhead). Leave core craft untouched until support/flow friction is mapped.
4. Screen every job sequentially through Steps 1 -> 2 -> 3 -> 4 -> 5, recording verdict: `DELETE`, `HAND_RUN_FIRST`, `KEEP_BY_HAND`, or `AUTOMATE` (with `target_rung` and `provisional`).
5. Rank recommendations: `DELETE` first, then unconditional `AUTOMATE` sorted by weekly hours reclaimed, then `HAND_RUN_FIRST`, then `KEEP_BY_HAND` (list provisional items after unconditional items of the same verdict).
6. Draft blueprints for the top 3 `AUTOMATE` candidates using `automate-last`.
7. Add one `weekly-cadence` plan (top 2-3 metrics/owners), one `dogfood-audit` walk, and one `moat-survival-review` trigger so the system keeps self-correcting.
8. Save `automation-map/automation-map.json` (starting from [templates/automation-map.template.json](templates/automation-map.template.json)) and render Markdown + HTML:
   ```bash
   python3 "<skill-dir>/scripts/render_map.py" "automation-map/automation-map.json" --out-dir "automation-map"
   ```

### Mode B: Single-Process Pipeline
Carry one shared Process Frame (goal in customer words, current baseline, stretch goal, constraints) through `question-requirements` -> `delete-steps` -> `simplify-optimize` -> `accelerate-cycle-time` -> `automate-last`. Trigger `radical-rethink` if the simplified process still cannot meet the stretch goal or budget cap.

### Mode C: Specialist Routing
When the user already targets one narrow symptom, route directly to the single matching skill, announce it in one line, and return its structured output plus the recommended `Next:` skill.

## Output Standard

End every orchestration run with:
- Exact verdict summary (hours/week baseline, hours reclaimed, deletions first, automation queue, open blockers)
- Created or updated file paths (e.g., `automation-map/automation-map.md`, `.json`, `.html`)
- `Next: <single concrete action or skill>`
- `Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT` (use `DONE_WITH_CONCERNS` whenever any verdict is provisional)
