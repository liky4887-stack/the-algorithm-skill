#!/usr/bin/env python3
"""Deterministic readiness gate checker for Step 5 (Automate Last)."""

from __future__ import annotations

import argparse
import json


def evaluate(args: argparse.Namespace) -> dict[str, object]:
    missing_prereqs: list[str] = []
    if not args.requirements_questioned:
        missing_prereqs.append("Step 1: question-requirements")
    if not args.steps_deleted:
        missing_prereqs.append("Step 2: delete-steps")
    if not args.simplified:
        missing_prereqs.append("Step 3: simplify-optimize")
    if not args.cycle_stable:
        missing_prereqs.append("Step 4: accelerate-cycle-time")

    if args.high_judgment_craft:
        return {
            "verdict": "KEEP_BY_HAND",
            "target_rung": 2,
            "build_layer": "Manual + Written Standard",
            "provisional": False,
            "reasons": ["Core human judgment/trust/craft item should remain human-led; automate supporting prep only."],
            "next_skill": "simplify-optimize",
        }

    survival_mode = args.runway_days is not None and args.runway_days < 30
    provisional = not args.data_authorized

    if missing_prereqs:
        return {
            "verdict": "HAND_RUN_FIRST",
            "target_rung": 1 if len(missing_prereqs) >= 2 else 2,
            "build_layer": "Manual (Tent Protocol / Low-Tech Visual Control)",
            "provisional": provisional,
            "missing_gates": missing_prereqs,
            "survival_mode_alert": survival_mode,
            "next_skill": missing_prereqs[0].split(": ")[1],
        }

    if args.desired_rung == 4 and args.rung3_accepted_runs < 5:
        return {
            "verdict": "AUTOMATE",
            "target_rung": 3,
            "promotion_blocked": True,
            "build_layer": "Triggered Skill / No-Code Glue (Human-in-the-Loop)",
            "provisional": provisional,
            "survival_mode_alert": survival_mode,
            "runs_needed_for_rung4": 5 - args.rung3_accepted_runs,
            "reasons": [
                f"Need 5 consecutive accepted Rung 3 runs before Rung 4 autonomy (currently {args.rung3_accepted_runs})."
            ],
            "next_skill": "weekly-cadence",
        }

    if survival_mode:
        layer = "Manual / Low-Cost No-Code Glue Only (cash runway < 30d)"
    elif args.desired_rung == 4 and not provisional:
        layer = "Autonomous Agent / Scheduled Workflow (requires explicit user approval)"
    else:
        layer = "Triggered Skill / No-Code Glue (Stage B)"

    reasons = ["Steps 1-4 passed."]
    if provisional:
        reasons.append("Client/sensitive data authorization unverified; hold build as provisional until cleared.")
    if survival_mode:
        reasons.append(f"Adjusted runway is {args.runway_days} days (< 30d): avoid heavy custom software spend.")

    return {
        "verdict": "AUTOMATE",
        "target_rung": args.desired_rung if not provisional else min(args.desired_rung, 3),
        "promotion_blocked": provisional and args.desired_rung == 4,
        "build_layer": layer,
        "provisional": provisional,
        "survival_mode_alert": survival_mode,
        "reasons": reasons,
        "next_skill": "weekly-cadence",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate Step 5 Automation Readiness Gate.")
    parser.add_argument("--requirements-questioned", action="store_true")
    parser.add_argument("--steps-deleted", action="store_true")
    parser.add_argument("--simplified", action="store_true")
    parser.add_argument("--cycle-stable", action="store_true")
    parser.add_argument("--data-authorized", action="store_true", help="Target AI/runtime cleared for data sensitivity")
    parser.add_argument("--high-judgment-craft", action="store_true", help="Core human trust/craft activity")
    parser.add_argument("--runway-days", type=float, default=None, help="Adjusted cash runway (cash - payable days)")
    parser.add_argument("--rung3-accepted-runs", type=int, default=0, help="Consecutive accepted Rung 3 runs logged")
    parser.add_argument("--desired-rung", type=int, choices=[1, 2, 3, 4], default=3)
    args = parser.parse_args()

    print(json.dumps(evaluate(args), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
