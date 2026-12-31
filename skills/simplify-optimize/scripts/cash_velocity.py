#!/usr/bin/env python3
"""Calculate working capital savings from cycle-time compression and adjusted cash runway."""

from __future__ import annotations

import argparse
import json


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute Velocity of Cash and adjusted runway metrics.")
    parser.add_argument("--current-days", type=float, required=True, help="Current end-to-end cycle time (days)")
    parser.add_argument("--target-days", type=float, required=True, help="Target cycle time (days)")
    parser.add_argument("--daily-cogs", type=float, default=0.0, help="Daily cash tied up in WIP / COGS")
    parser.add_argument("--cash-days", type=float, default=None, help="Total cash days on hand")
    parser.add_argument("--payable-days", type=float, default=None, help="Max supplier payable days owed")
    args = parser.parse_args()

    if args.current_days <= 0 or args.target_days <= 0:
        raise SystemExit("Error: cycle days must be positive numbers.")

    wc_ratio = args.target_days / args.current_days
    speedup = args.current_days / args.target_days
    reduction_pct = (1.0 - wc_ratio) * 100.0

    result: dict[str, object] = {
        "current_cycle_days": args.current_days,
        "target_cycle_days": args.target_days,
        "speedup_factor": round(speedup, 2),
        "working_capital_needed_pct_of_baseline": round(wc_ratio * 100.0, 2),
        "working_capital_reduction_pct": round(reduction_pct, 2),
    }

    if args.daily_cogs > 0:
        current_wc = args.current_days * args.daily_cogs
        target_wc = args.target_days * args.daily_cogs
        result["current_working_capital"] = round(current_wc, 2)
        result["target_working_capital"] = round(target_wc, 2)
        result["working_capital_freed"] = round(current_wc - target_wc, 2)

    if args.cash_days is not None and args.payable_days is not None:
        net_runway = args.cash_days - args.payable_days
        result["adjusted_cash_runway_days"] = round(net_runway, 2)
        result["survival_mode_alert"] = net_runway < 30

    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
