# The Automation Ladder & Anti-Premature-Automation Playbook

## Table of Contents
1. The "Alien Dreadnought" Failure Mode
2. Manual-First "Tent" Protocol
3. Low-Tech Visual Control ("Fisher-Price" Principle)
4. Gamified Manual Scorecards
5. Manual -> No-Code -> Software Ladder
6. The 4-Rung Agent Autonomy Ladder

## 1. The "Alien Dreadnought" Failure Mode

Hyper-automating an immature process produces silent compounding failure:
- Machines/scripts lack human peripheral vision and real-time error recovery.
- One upstream variance cascades into jammed queues, repair overtime, and rigid code that engineers resist deleting.
- Under tight cash runway (`cash_days - payable_days < 30`), heavy capital or engineering spend on premature automation directly threatens survival.

## 2. Manual-First "Tent" Protocol

When a high-tech flow stalls:
1. Build a lightweight, low-cost parallel line outside the rigid system using human operators.
2. Place needed inputs/context directly beside operators ("concierge" handoff) so they stay in flow without walking/searching.
3. Strip non-essential steps dynamically in real time until output climbs rapidly (often 2x–10x in weeks).
4. Reintroduce automation **one validated step at a time**—never as a monolithic big-bang rewrite.

## 3. Low-Tech Visual Control ("Fisher-Price" Principle)

When RFID, telemetry, or real-time dashboards fail or lag behind reality:
- Replace brittle tech with unmistakable simple signals (color-coded statuses, clear labels, fixed zones, daily overview snapshots).
- Run the low-tech control system until the team masters the root flow and eliminates exceptions.
- Only then digitize the proven tracking columns into a live automated dashboard.

## 4. Gamified Manual Scorecards

Before software enforces speed, align human motivation cleanly:
- Assign transparent **weighted points** by true job complexity/value (not raw ticket count).
- Post daily/weekly visible scoreboards that reward quality completion (rework deducts points).
- Keep prizes meaningful yet modest—visibility, craft pride, and friendly peer pacing often unlock multi-fold output lifts.

## 5. Manual -> No-Code -> Software Ladder

| Layer | Appropriate When | Typical Stack |
| --- | --- | --- |
| **1. Manual** | Process < 3 months old, rules changing weekly, low volume | Spreadsheets, forms, checklists, shared docs, printed/kanban boards |
| **2. No-Code Glue** | Inputs/outputs stable, exceptions < 15%, volume growing | Webhooks, Zapier/Make/n8n, templated PDFs, automated reminders |
| **3. Software / SaaS** | Repeatable high-volume engine, proven unit economics | Dedicated DB, structured APIs, custom UI, audited permissions |

## 6. The 4-Rung Agent Autonomy Ladder

- **Rung 1 — Manual:** A human runs the job and records edge cases, inputs, and failure modes.
- **Rung 2 — Documented Standard:** Written `BLUEPRINT.md` defines exact inputs, steps, exclusions, and quality checks.
- **Rung 3 — Triggered Skill / Assistant:** Human invokes the AI agent/workflow on demand and reviews every output. Log each accepted run in `runs.md` (`YYYY-MM-DD | run | accepted/edited/rejected | note`).
- **Rung 4 — Autonomous Scheduled/Event Agent:** Unlocked **only** when: (a) Steps 1–4 pass, (b) data processing is cleared, (c) **5 consecutive Rung 3 runs** are logged as accepted without material error, (d) guardrails stop outward/destructive actions without approval, and (e) owner explicitly approves activation.
