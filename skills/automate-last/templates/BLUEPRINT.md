# Agent / Automation Blueprint — {{WORKFLOW_NAME}}

- **Slug:** `{{SLUG}}`
- **Owner:** {{OWNER}}
- **Verdict:** {{AUTOMATE | HAND_RUN_FIRST | KEEP_BY_HAND}}
- **Current Rung:** {{1 | 2 | 3 | 4}} -> **Target Rung:** {{2 | 3 | 4}}
- **Build Layer:** {{Manual | No-Code Glue | Software / Agent}}
- **Provisional (Data Auth Pending):** {{yes | no}}

## 1. Outcome & Scope
- **Customer-paid outcome:** {{OUTCOME}}
- **Trigger:** {{EVENT / SCHEDULE / MANUAL}}
- **Frequency / Hours Reclaimed:** {{FREQ}} / {{HOURS_WK}} hrs/wk

## 2. Inputs & Outputs
- **Required inputs (structured):** {{INPUTS}}
- **Expected output artifact:** {{OUTPUT}}
- **Allowed defect / exception codes:** {{ENUMS}}

## 3. Hard Guardrails & Approvals
- **Never auto-execute:** sending external messages, payments/charges, deleting records, publishing public posts, legal/medical commitments.
- **Escalation rule:** {{WHEN_TO_STOP_AND_ASK}}
- **Client/sensitive data authorization:** {{VERIFIED | PENDING}}

## 4. Promotion Gate (Rung 3 -> Rung 4)
Track runs in `agents/{{SLUG}}/runs.md`:
- Required: **5 consecutive accepted Rung 3 runs** with zero unapproved outward actions.
- Rollback trigger: {{FAILURE_CONDITION_TO_DROP_BACK_TO_RUNG_3}}

## 5. First-Week Metrics
- Cycle time target: {{TARGET}}
- Acceptance rate target: {{RATE}}%
- Weekly owner review: {{DAY}}
