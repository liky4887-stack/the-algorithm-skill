---
name: incentive-bottleneck-check
description: "Run the foundational operational reality check before optimizing or automating: locate bottlenecks via inventory/backlog pileups (Theory of Constraints), trace upstream root causes, audit incentive misalignment (rewarding leads or volume instead of completed outcomes), execute the halt-intake-and-clear-backlog reset, and compute adjusted cash runway (cash days minus payable days). Use when the user reports: piling-up queues or inventory, strong demand with weak conversion, unfollowed leads, stalled production lines, misaligned KPIs/commissions, or tight cash runway (تراكم المهام، عملاء بدون متابعة، تعارض الحوافز، عنق الزجاجة، سيولة نقدية)."
---

# Incentive & Bottleneck Check (Stage 0 Diagnostic)

Before deleting steps or designing automation, inspect reality on the floor. A system moves no faster than its slowest constraint, and broken incentives silently drop valuable demand while dashboards look busy.

## Workflow

Read [references/diagnostic-playbook.md](references/diagnostic-playbook.md) for full diagnostic patterns and KPI mismatch tables.

1. **Calculate Adjusted Cash Runway**: Ask for total cash days on hand and maximum supplier/vendor payable days. Compute `adjusted_runway = cash_days - payable_days`. Flag `< 30 days` as survival mode (freeze non-essential automation and focus on immediate cash conversion).
2. **Locate the Pileup Signal**: Ask where unfinished work, unused parts, unreviewed tickets, or uncontacted leads physically or digitally accumulate. Inventory buildup marks the downstream symptom; the real constraint sits upstream or at the next station.
3. **Trace Upstream Root Cause**: Walk backward step by step from the pileup rather than adding headcount or tools around it. Separate local symptoms from the single constraint starving or blocking flow.
4. **Audit Incentives vs. Customer Outcome**: Check what each role is paid, scored, or praised for vs. what creates revenue or resolved customer outcomes. Flag split-funnel traps (e.g., rewarding lead creation with zero credit for follow-up/close, or rewarding ticket closes instead of first-time resolution).
5. **Run Firsthand Sample Check**: Test the live funnel or queue as a customer (e.g., submit test inquiries using distinct tags/emails and measure real follow-up). Quantify total dropped items hiding in the backlog.
6. **Prescribe the Reset**: When a large high-value backlog exists, recommend temporarily **halting new top-of-funnel intake** until the active backlog is cleared and incentives are realigned.

## Output Template

```markdown
## INCENTIVE & BOTTLENECK CHECK

- **Adjusted Cash Runway:** <cash_days> - <payable_days> = <net_days> days (<mode>)
- **Pileup Location:** <where work accumulates + count>
- **Upstream Root Cause:** <constraint identified>
- **Incentive Mismatch:** <current reward vs. desired outcome>
- **Reset Action:** <halt-intake / backlog-clearing / KPI fix>

Next: question-requirements (or dogfood-audit if funnel follow-up is unverified)
Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
```
