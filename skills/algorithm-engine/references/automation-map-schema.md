# Automation Map JSON Schema

`scripts/render_map.py` validates this structure and renders both Markdown and self-contained HTML reports.

## Top-Level Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `business_name` | string | yes | Company, team, or system name |
| `audit_date` | string | yes | ISO date (`YYYY-MM-DD`) |
| `cash_runway_note` | string | no | Optional adjusted runway (`cash_days - payable_days`) |
| `summary_goal` | string | yes | Single-sentence north star outcome |
| `status` | enum | yes | `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, `NEEDS_CONTEXT` |
| `jobs` | array | yes | List of audited recurring jobs |
| `weekly_cadence_top3` | array | no | Top 2-3 problems with `problem`, `owner`, `metric`, `target` |
| `next_moves` | array | yes | 3-5 ordered concrete moves (deletions first) |

## Job Entry Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | string | yes | Unique slug (`invoice-reminders`) |
| `name` | string | yes | Plain-language job title |
| `owner` | string | yes | Role or person responsible |
| `runs_per_week` | number | yes | Execution count per week (`>= 0`) |
| `hours_per_week` | number | yes | Total hours/week spent today (`>= 0`) |
| `estimated_hours_saved` | number | yes | Expected hours/week reclaimed (`0 <= saved <= hours_per_week`) |
| `is_estimate` | boolean | no | Mark `true` if hours were estimated |
| `verdict` | enum | yes | `DELETE`, `AUTOMATE`, `HAND_RUN_FIRST`, `KEEP_BY_HAND` |
| `target_rung` | integer | no | `1`, `2`, `3`, or `4` (applicable for `AUTOMATE`/`HAND_RUN_FIRST`) |
| `provisional` | boolean | yes | `true` if an open question or data check blocks action |
| `open_question` | string | no | Required when `provisional` is `true` |
| `data_sensitivity` | enum | no | `none`, `internal`, `client_pii`, `health`, `financial_payment` |
| `earliest_failed_step` | string | no | `step_1`, `step_2`, `step_3`, `step_4`, `step_5`, or `none` |
| `reason` | string | yes | Concise evidence-backed rationale |
| `accepted_runs` | integer | no | Logged accepted Rung 3 runs (`>= 0`) |
