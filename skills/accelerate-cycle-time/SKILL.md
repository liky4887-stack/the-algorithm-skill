---
name: accelerate-cycle-time
description: "Execute Step 4 of The Algorithm: dramatically compress end-to-end cycle time on a simplified process to boost throughput and cash velocity on existing fixed resources. Measures Cycle Time vs. Touch Time (exposure of hidden waiting gaps), locates the #1 bottleneck, replaces sequential relay races with concurrent parallel execution, builds a Single Source of Truth (S&OP / live nerve center), co-locates decision-makers at the constraint, sets up executive fast-track halo teams, and runs weekly +50% speed stretch targets. Use when the user asks: why does this take so long, find the bottleneck, speed up turnaround, measure cycle vs touch time, run steps in parallel, or build a live ops visibility dashboard (تسريع زمن الدورة، تقليل وقت الانتظار، عنق الزجاجة، العمل بالتوازي، لوحة متابعة العمليات)."
---

# Accelerate Cycle Time (Step 4)

**Prerequisite gate:** Never accelerate an uncut, messy legacy process—speeding up waste just breaks faster. If unnecessary steps or unclear standards still exist, reply `BLOCKED` and route back to `delete-steps` or `simplify-optimize`.

Faster cycle time does two things simultaneously: multiplies output using the same fixed assets (unlocking growth and faster cash flow) and forces hidden quality defects to surface so they can be fixed at the root.

## Workflow

Read [references/acceleration-playbook.md](references/acceleration-playbook.md) for parallelization, live S&OP nerve-center, and fast-track halo-team patterns.

1. **Gate-Check Steps 1-3**: Confirm rules were questioned, unpaid steps removed, and a repeatable standard is in place.
2. **Measure Cycle Time vs. Touch Time**:
   - Clock **Cycle Time** strictly from customer start to customer finish (e.g., keys dropped -> keys returned; order placed -> order delivered).
   - Measure **Touch Time** strictly when a human or machine actively changes the work.
   - Run the deterministic analyzer if you have stage-level data:
     ```bash
     python3 "<skill-dir>/scripts/cycle_time_audit.py" "stages.json"
     ```
   - The gap (`cycle_time - touch_time`) is pure waiting waste—your highest-leverage speed opportunity.
3. **Locate the Slowest Constraint**: Identify the single stage with the longest wait, lowest efficiency, or largest WIP queue. Remember: speeding up non-bottlenecks increases pileup without speeding end-to-end delivery.
4. **Shift Relay Race -> Concurrent Execution**: Put cross-functional leads in the same room/channel so design, sourcing, compliance, and fulfillment run in parallel rather than handing off sequentially.
5. **Co-Locate at the Bottleneck**: Eliminate multi-day ping-pong cycles by placing decision authority directly beside the slowest process (turning weeks of back-and-forth into minutes).
6. **Build a Single Source of Truth (Nerve Center)**: Replace siloed spreadsheets and shouting matches with one live operational plan connecting demand, supply, capacity, and delivery forecasts—prototype fast (even a messy working v1) before polishing infrastructure.
7. **Bring Capacity Closer to Customers**: Shorten last-mile latency by staging fulfillment closer to end demand (e.g., micro-hubs or stores as dispatch nodes).
8. **Use Fast-Track Halo Architecture** (for legacy organizations): Spin up a small autonomous team, suspend non-safety approvals, appoint one decision-maker reporting directly to a top executive whose job is clearing blockers—then scale the winning speed norm company-wide.
9. **Push +50% Speed Weekly**: Set weekly stretch targets (+50% faster per week until physical limits appear) and inspect *exactly where the process breaks* to pick next week's fix.

## Output Template

```markdown
## ACCELERATE CYCLE TIME: <process>

- **Cycle Time:** <total> | **Touch Time:** <active> | **Wait Gap:** <gap> (PCE: <pct>%)
- **Primary Bottleneck:** <stage + reason>
- **Structural Fix:** <parallelization / co-location / live S&OP / closer-to-customer>
- **Weekly Stretch Target:** <+50% target + break-point to monitor>

Next: automate-last (only after simplified flow proves stable at target speed)
Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
```
