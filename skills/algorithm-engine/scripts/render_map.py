#!/usr/bin/env python3
"""Validate an automation-map.json file and render Markdown + self-contained HTML."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any

VALID_VERDICTS = {"DELETE", "AUTOMATE", "HAND_RUN_FIRST", "KEEP_BY_HAND"}
VALID_STATUSES = {"DONE", "DONE_WITH_CONCERNS", "BLOCKED", "NEEDS_CONTEXT"}
VERDICT_ORDER = {"DELETE": 0, "AUTOMATE": 1, "HAND_RUN_FIRST": 2, "KEEP_BY_HAND": 3}


def validate_map(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Root JSON value must be an object."]

    for field in ("business_name", "audit_date", "summary_goal", "status", "jobs", "next_moves"):
        if field not in data:
            errors.append(f"Missing required top-level field: {field}")

    if data.get("status") not in VALID_STATUSES:
        errors.append(f"Invalid status {data.get('status')!r}; expected one of {sorted(VALID_STATUSES)}")

    jobs = data.get("jobs")
    if not isinstance(jobs, list) or not jobs:
        errors.append("'jobs' must be a non-empty list.")
        return errors

    seen_ids: set[str] = set()
    has_provisional = False
    for idx, job in enumerate(jobs):
        prefix = f"jobs[{idx}]"
        if not isinstance(job, dict):
            errors.append(f"{prefix} must be an object.")
            continue
        for f in ("id", "name", "owner", "runs_per_week", "hours_per_week", "estimated_hours_saved", "verdict", "provisional", "reason"):
            if f not in job:
                errors.append(f"{prefix}: missing required field '{f}'")
        jid = job.get("id")
        if isinstance(jid, str):
            if jid in seen_ids:
                errors.append(f"{prefix}: duplicate job id '{jid}'")
            seen_ids.add(jid)
        verdict = job.get("verdict")
        if verdict not in VALID_VERDICTS:
            errors.append(f"{prefix}: invalid verdict {verdict!r}")
        hpw = job.get("hours_per_week", 0)
        saved = job.get("estimated_hours_saved", 0)
        if not isinstance(hpw, (int, float)) or hpw < 0:
            errors.append(f"{prefix}: hours_per_week must be a non-negative number")
        if not isinstance(saved, (int, float)) or saved < 0 or (isinstance(hpw, (int, float)) and saved > hpw):
            errors.append(f"{prefix}: estimated_hours_saved must be between 0 and hours_per_week")
        if job.get("provisional") is True:
            has_provisional = True
            if not job.get("open_question"):
                errors.append(f"{prefix}: provisional=true requires 'open_question'")

    if has_provisional and data.get("status") == "DONE":
        errors.append("Status cannot be DONE when any job has provisional=true; use DONE_WITH_CONCERNS.")

    return errors


def sort_jobs(jobs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        jobs,
        key=lambda j: (
            VERDICT_ORDER.get(j["verdict"], 99),
            1 if j.get("provisional") else 0,
            -float(j.get("estimated_hours_saved", 0)),
            j["name"].lower(),
        ),
    )


def summarize(jobs: list[dict[str, Any]]) -> dict[str, Any]:
    total_hours = sum(float(j["hours_per_week"]) for j in jobs)
    uncond_saved = sum(float(j["estimated_hours_saved"]) for j in jobs if not j.get("provisional"))
    prov_saved = sum(float(j["estimated_hours_saved"]) for j in jobs if j.get("provisional"))
    counts = {v: sum(1 for j in jobs if j["verdict"] == v) for v in VALID_VERDICTS}
    return {
        "total_hours": round(total_hours, 2),
        "uncond_saved": round(uncond_saved, 2),
        "prov_saved": round(prov_saved, 2),
        "counts": counts,
    }


def render_markdown(data: dict[str, Any]) -> str:
    jobs = sort_jobs(data["jobs"])
    stats = summarize(jobs)
    lines = [
        f"# AUTOMATION MAP: {data['business_name']}",
        "",
        f"**Audit date:** {data['audit_date']}  ",
        f"**Status:** `{data['status']}`  ",
        f"**Goal:** {data['summary_goal']}",
    ]
    if data.get("cash_runway_note"):
        lines.append(f"**Adjusted Cash Runway:** {data['cash_runway_note']}")
    lines += [
        "",
        "## Summary",
        "",
        f"| Metric | Value |",
        f"| --- | --- |",
        f"| Weekly hours audited | {stats['total_hours']} h |",
        f"| Hours reclaimed (unconditional) | {stats['uncond_saved']} h/wk |",
        f"| Hours reclaimed (provisional) | {stats['prov_saved']} h/wk |",
        f"| DELETE | {stats['counts']['DELETE']} |",
        f"| AUTOMATE | {stats['counts']['AUTOMATE']} |",
        f"| HAND_RUN_FIRST | {stats['counts']['HAND_RUN_FIRST']} |",
        f"| KEEP_BY_HAND | {stats['counts']['KEEP_BY_HAND']} |",
        "",
    ]

    sections = [
        ("DELETE", "STOP DOING (DELETE)"),
        ("AUTOMATE", "TURN INTO AGENTS / SKILLS (AUTOMATE)"),
        ("HAND_RUN_FIRST", "RUN BY HAND FIRST"),
        ("KEEP_BY_HAND", "KEEP BY HAND"),
    ]
    for code, heading in sections:
        subset = [j for j in jobs if j["verdict"] == code]
        lines += [f"## {heading}", ""]
        if not subset:
            lines += ["_None._", ""]
            continue
        lines += [
            "| Job | Owner | Hrs/wk | Saved/wk | Rung | Status | Rationale |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
        for j in subset:
            est = " (est)" if j.get("is_estimate") else ""
            rung = f"Rung {j['target_rung']}" if j.get("target_rung") else "-"
            flag = f"PROVISIONAL: {j.get('open_question', '')}" if j.get("provisional") else "Confirmed"
            lines.append(
                f"| {j['name']} | {j['owner']} | {j['hours_per_week']}{est} | {j['estimated_hours_saved']} | {rung} | {flag} | {j['reason']} |"
            )
        lines.append("")

    if data.get("weekly_cadence_top3"):
        lines += ["## Weekly Cadence (Top Focus)", "", "| Problem | Owner | Metric | Target |", "| --- | --- | --- | --- |"]
        for item in data["weekly_cadence_top3"]:
            lines.append(f"| {item.get('problem','')} | {item.get('owner','')} | {item.get('metric','')} | {item.get('target','')} |")
        lines.append("")

    lines += ["## Next Moves", ""]
    for i, move in enumerate(data["next_moves"], start=1):
        lines.append(f"{i}. {move}")
    lines.append("")
    return "\n".join(lines)


def render_html(data: dict[str, Any]) -> str:
    jobs = sort_jobs(data["jobs"])
    stats = summarize(jobs)
    esc = html.escape
    colors = {
        "DELETE": "#c0392b",
        "AUTOMATE": "#1e8449",
        "HAND_RUN_FIRST": "#b7791f",
        "KEEP_BY_HAND": "#4a5568",
    }
    rows_html = []
    for j in jobs:
        badge_color = colors.get(j["verdict"], "#333")
        prov = (
            f'<div class="open-q">Open question: {esc(str(j.get("open_question", "")))}</div>'
            if j.get("provisional")
            else ""
        )
        rung = f"Rung {j['target_rung']}" if j.get("target_rung") else "—"
        est = " (est)" if j.get("is_estimate") else ""
        rows_html.append(
            f"""
            <tr>
              <td><strong>{esc(str(j['name']))}</strong><div class="muted">{esc(str(j['reason']))}</div>{prov}</td>
              <td>{esc(str(j['owner']))}</td>
              <td><span class="badge" style="background:{badge_color}">{esc(j['verdict'])}</span></td>
              <td>{esc(str(j['hours_per_week']))}{est} h</td>
              <td><strong>{esc(str(j['estimated_hours_saved']))} h</strong></td>
              <td>{esc(rung)}</td>
            </tr>"""
        )

    cadence_html = ""
    if data.get("weekly_cadence_top3"):
        items = "".join(
            f"<li><strong>{esc(str(c.get('problem','')))}</strong> — Owner: {esc(str(c.get('owner','')))} | Metric: {esc(str(c.get('metric','')))} ({esc(str(c.get('target','')))})</li>"
            for c in data["weekly_cadence_top3"]
        )
        cadence_html = f'<section class="card"><h2>Weekly Cadence (Top Focus)</h2><ul>{items}</ul></section>'

    moves_html = "".join(f"<li>{esc(str(m))}</li>" for m in data["next_moves"])
    runway_html = (
        f'<p class="muted"><strong>Adjusted Runway:</strong> {esc(str(data["cash_runway_note"]))}</p>'
        if data.get("cash_runway_note")
        else ""
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Automation Map — {esc(str(data['business_name']))}</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 24px; background: #f6f7f9; color: #1a202c; }}
    .wrap {{ max-width: 1080px; margin: 0 auto; }}
    header {{ margin-bottom: 20px; }}
    h1 {{ margin: 0 0 6px; font-size: 26px; }}
    .muted {{ color: #5a6577; font-size: 13px; margin-top: 4px; }}
    .open-q {{ color: #9c4221; background: #fffaf0; border-left: 3px solid #dd6b20; padding: 4px 8px; margin-top: 6px; font-size: 12px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin-bottom: 20px; }}
    .kpi {{ background: #fff; border-radius: 10px; padding: 14px 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
    .kpi .label {{ font-size: 12px; color: #5a6577; text-transform: uppercase; letter-spacing: 0.04em; }}
    .kpi .val {{ font-size: 24px; font-weight: 700; margin-top: 4px; }}
    .card {{ background: #fff; border-radius: 10px; padding: 18px; margin-bottom: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
    th, td {{ text-align: left; padding: 10px 8px; border-bottom: 1px solid #edf2f7; vertical-align: top; }}
    th {{ font-size: 12px; text-transform: uppercase; color: #5a6577; }}
    .badge {{ display: inline-block; color: #fff; font-size: 11px; font-weight: 700; padding: 3px 8px; border-radius: 999px; white-space: nowrap; }}
    ol, ul {{ margin: 8px 0 0; padding-left: 20px; line-height: 1.6; }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>Automation Map: {esc(str(data['business_name']))}</h1>
      <p class="muted">Audit date: {esc(str(data['audit_date']))} · Status: <strong>{esc(str(data['status']))}</strong></p>
      <p>{esc(str(data['summary_goal']))}</p>
      {runway_html}
    </header>
    <div class="grid">
      <div class="kpi"><div class="label">Audited Hours / Wk</div><div class="val">{stats['total_hours']} h</div></div>
      <div class="kpi"><div class="label">Reclaimed (Confirmed)</div><div class="val">{stats['uncond_saved']} h</div></div>
      <div class="kpi"><div class="label">Reclaimed (Provisional)</div><div class="val">{stats['prov_saved']} h</div></div>
      <div class="kpi"><div class="label">Delete / Automate</div><div class="val">{stats['counts']['DELETE']} / {stats['counts']['AUTOMATE']}</div></div>
    </div>
    <section class="card">
      <h2>All Audited Jobs</h2>
      <table>
        <thead><tr><th>Job &amp; Rationale</th><th>Owner</th><th>Verdict</th><th>Hrs/Wk</th><th>Saved/Wk</th><th>Rung</th></tr></thead>
        <tbody>{''.join(rows_html)}</tbody>
      </table>
    </section>
    {cadence_html}
    <section class="card">
      <h2>Next Moves (Deletions First)</h2>
      <ol>{moves_html}</ol>
    </section>
  </div>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and render an Algorithm Engine automation map.")
    parser.add_argument("input_json", help="Path to automation-map.json")
    parser.add_argument("--out-dir", help="Directory to write automation-map.md and automation-map.html")
    parser.add_argument("--dry-run", action="store_true", help="Validate only; do not write output files")
    args = parser.parse_args()

    in_path = Path(args.input_json)
    if not in_path.is_file():
        print(f"Error: file not found: {in_path}", file=sys.stderr)
        return 1

    try:
        data = json.loads(in_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"Error: invalid JSON in {in_path}: {exc}", file=sys.stderr)
        return 1

    errors = validate_map(data)
    if errors:
        print("Validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f" - {err}", file=sys.stderr)
        return 1

    print(f"Validation PASSED: {len(data['jobs'])} jobs, status={data['status']}")
    if args.dry_run:
        return 0

    out_dir = Path(args.out_dir) if args.out_dir else in_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    md_path = out_dir / "automation-map.md"
    html_path = out_dir / "automation-map.html"
    md_path.write_text(render_markdown(data), encoding="utf-8")
    html_path.write_text(render_html(data), encoding="utf-8")
    print(f"Wrote {md_path}")
    print(f"Wrote {html_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
