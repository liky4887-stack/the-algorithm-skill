# The Algorithm Skills Suite

A modular suite of **12 interoperable Agent Skills** distilled from Jon McNeill's *The Algorithm* (2026), built to help teams and founders run any business, workflow, or product through **the five sequential steps, radical rethinking, and three cultural engines** before automating.

> **Important Attribution:** This repository contains original instructions, checklists, templates, and Python tooling inspired by the concepts in *The Algorithm* by Jon McNeill (Portfolio/Penguin, 2026). It does **not** reproduce copyrighted book text or chapters. Modeled architecturally after the open-source single-skill approach in `JensHeitmann/the-algorithm`, expanded into a full 12-skill modular operating system.

## Why 12 Skills Instead of 1?

1. **Progressive context loading:** Agents load only the exact chapter/stage needed for the current bottleneck, keeping reasoning crisp and low-noise.
2. **Enforced sequence:** `algorithm-engine` blocks jumping straight to automation (`automate-last`) until earlier stages pass.
3. **Reusable tools:** Includes deterministic, zero-dependency Python 3 scripts for routing (EN/AR), Automation Map rendering (Markdown + interactive HTML), cash-velocity math, cycle-time vs. touch-time analysis, and automation readiness gates.

## The 12-Skill Map

| # | Skill | Book Section | Purpose | Bundled Scripts |
| --- | --- | --- | --- | --- |
| 1 | `algorithm-engine` | Full Loop + Intro | Master orchestrator, router, Automation Map builder | `route_request.py`, `render_map.py` |
| 2 | `incentive-bottleneck-check` | Introduction | Pileup/TOC bottleneck diagnosis, incentive audit, halt-intake reset, runway | — |
| 3 | `question-requirements` | Chapter 1 (Step 1) | Physics/law vs. habit/boilerplate, one-size-fits-all & exception framing | — |
| 4 | `delete-steps` | Chapter 2 (Step 2) | 80% cut target, customer-pays test, Ignorant Robot test, choice collapse | — |
| 5 | `simplify-optimize` | Chapter 3 (Step 3) | Defeat accretion, single-sentence standard, anti-Babel taxonomy, cash velocity | `cash_velocity.py` |
| 6 | `accelerate-cycle-time` | Chapter 4 (Step 4) | Cycle vs. touch time, parallel execution, S&OP nerve center, +50%/wk stretch | `cycle_time_audit.py` |
| 7 | `automate-last` | Chapter 5 (Step 5) | Anti-premature-automation gate, manual tent protocol, Rung 1–4 ladder | `readiness_gate.py` |
| 8 | `radical-rethink` | Chapter 6 | All 5 steps combined, S/M/L/XL triage, fine-print audit, picks & shovels | — |
| 9 | `expand-product-experience` | Chapter 7 (Culture 1) | 8-stage lifecycle, make-or-break filter, recurring revenue, "Is it fun?" | — |
| 10 | `weekly-cadence` | Chapter 8 (Culture 2) | Weekly 2–3 bottleneck solving, upstream walk, Ninjas AI squads, scorecards | — |
| 11 | `dogfood-audit` | Chapter 9 (Culture 3) | 20% rule, mystery shop, YouTube Doctrine, magic front-line question | — |
| 12 | `moat-survival-review` | What's Next | Shakeout defensibility, breakthrough-decay audit, recurring flywheel | — |

## Quick Start (English)

1. Validate all 12 skills locally:
   ```bash
   python3 scripts/validate_all.py
   ```
2. Install into Claude Code, Codex, Cursor, or Cue (see [docs/install.md](docs/install.md)).
3. Trigger the master orchestrator:
   - `"Run the full algorithm on my business and build an automation map."`
   - `"Audit why our leads aren't converting before we buy a CRM."`
   - `"Am I ready to automate my onboarding workflow?"`

## البدء السريع (العربية)

مجموعة متكاملة من **12 مهارة (Agent Skills)** مستخلصة من كتاب *The Algorithm* لجون ماكنيل، تتيح لك بناء أنظمة عمل **مؤتمتة بالكامل** بالترتيب الصحيح دون الوقوع في فخ الأتمتة المبكرة:

1. ابدأ دائماً بالمنسق الرئيسي `algorithm-engine` لتشخيص العملية وإنتاج خريطة الأتمتة (`automation-map.json` + `.md` + `.html`).
2. يمكنك استدعاء أي مهارة مباشرة بالعربية أو الإنجليزية، مثل:
   - «طبّق الخوارزمية كاملة على شركتي وأنشئ خريطة الأتمتة»
   - «افحص تراكم الطلبات وتعارض الحوافز في المبيعات»
   - «هل هذه العملية جاهزة للأتمتة أم تحتاج إلى التبسيط أولاً؟»

## Repository Structure

```text
the-algorithm-skills/
├── skills/                  # 12 standalone Agent Skills (each with SKILL.md)
├── docs/                    # Architecture & installation guides
├── examples/                # Sample automation map & stage timing JSON/outputs
├── scripts/                 # Repo-level validate_all.py & package_all.py
├── .github/workflows/       # CI validation workflow
├── AGENTS.md / CLAUDE.md    # Agent workspace entry instructions
├── CATALOG.md               # Trigger index & script CLI reference
└── LICENSE                  # MIT License (original instructions & code)
```

## Safety & Human-in-the-Loop Policy

- Skills never delete real statutory, safety, health, privacy, or financial controls without qualified expert verification.
- Client/sensitive data triggers a `provisional: true` hold until target AI/runtime authorization is confirmed.
- Rung 4 (autonomous scheduled/event execution) requires **5 consecutive accepted Rung 3 runs** plus explicit owner approval.
- Outward actions (messages, payments, public posts, deletions, commitments) always require explicit user approval.
