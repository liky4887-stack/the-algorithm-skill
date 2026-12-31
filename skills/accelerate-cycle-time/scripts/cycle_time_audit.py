#!/usr/bin/env python3
"""Compute cycle time, touch time, PCE%, #1 bottleneck, and +50% weekly speed targets."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def analyze(stages: list[dict[str, Any]], weekly_speedup: float = 1.5) -> dict[str, Any]:
    if not stages:
        raise ValueError("Stages list must not be empty.")

    total_touch = 0.0
    total_wait = 0.0
    enriched: list[dict[str, Any]] = []
    for s in stages:
        name = str(s["name"])
        touch = float(s.get("touch_minutes", 0.0))
        wait = float(s.get("wait_minutes", 0.0))
        wip = float(s.get("wip_count", 0.0))
        rework_pct = float(s.get("rework_pct", 0.0))
        if touch < 0 or wait < 0:
            raise ValueError(f"Negative duration in stage '{name}'")
        stage_total = touch + wait
        total_touch += touch
        total_wait += wait
        enriched.append(
            {
                "name": name,
                "touch_minutes": round(touch, 2),
                "wait_minutes": round(wait, 2),
                "stage_total_minutes": round(stage_total, 2),
                "wait_share_pct": 0.0,
                "wip_count": wip,
                "rework_pct": rework_pct,
                "score": round(stage_total + (wip * 10.0) + (rework_pct * 2.0), 2),
            }
        )

    total_cycle = total_touch + total_wait
    for item in enriched:
        item["wait_share_pct"] = round((item["wait_minutes"] / total_wait * 100.0) if total_wait > 0 else 0.0, 2)

    bottleneck = max(enriched, key=lambda x: (x["wait_minutes"], x["stage_total_minutes"], x["wip_count"]))
    pce = (total_touch / total_cycle * 100.0) if total_cycle > 0 else 0.0

    # Target durations over 4 weekly +50% speed sprints (cycle_time / 1.5^n)
    targets = [
        {"week": w, "target_cycle_minutes": round(total_cycle / (weekly_speedup ** w), 2)}
        for w in range(1, 5)
    ]

    return {
        "total_cycle_minutes": round(total_cycle, 2),
        "total_touch_minutes": round(total_touch, 2),
        "total_wait_minutes": round(total_wait, 2),
        "process_cycle_efficiency_pct": round(pce, 2),
        "primary_bottleneck": {
            "name": bottleneck["name"],
            "wait_minutes": bottleneck["wait_minutes"],
            "wait_share_pct": bottleneck["wait_share_pct"],
            "wip_count": bottleneck["wip_count"],
        },
        "weekly_stretch_targets": targets,
        "stages": enriched,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze Cycle Time vs. Touch Time from a JSON list of stages.")
    parser.add_argument("input_json", help="JSON file containing a list of stage objects or {'stages': [...]}")
    args = parser.parse_args()

    path = Path(args.input_json)
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    raw = json.loads(path.read_text(encoding="utf-8"))
    stages = raw["stages"] if isinstance(raw, dict) and "stages" in raw else raw
    result = analyze(stages)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
