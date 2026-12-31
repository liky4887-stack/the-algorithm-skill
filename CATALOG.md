# Skill Catalog & CLI Reference

## Full Trigger Matrix

| Skill | English Trigger Examples | Arabic Trigger Examples | Key Reference / Template |
| --- | --- | --- | --- |
| `algorithm-engine` | audit my business, automation map, run the full algorithm | تدقيق شركتي، خريطة الأتمتة، تطبيق الخوارزمية | `references/orchestration-rules.md`, `references/automation-map-schema.md`, `templates/automation-map.template.json` |
| `incentive-bottleneck-check` | unfollowed leads, backlog pileup, cash runway, KPI mismatch | تراكم المهام، عملاء بدون متابعة، تعارض الحوافز | `references/diagnostic-playbook.md` |
| `question-requirements` | why do we do this, challenge rules, one-size-fits-all | مراجعة المتطلبات، تحدي القواعد، مقاس واحد للجميع | `references/requirement-classes.md`, `templates/requirement-audit.md` |
| `delete-steps` | cut steps, shorten checkout, choice overload, nastiest moment | حذف الخطوات، تقليل النقرات، إزالة أسوأ لحظة | `references/deletion-playbook.md`, `templates/step-cut-map.md` |
| `simplify-optimize` | shorten SOPs, fix Babel free text, cash velocity, line balance | تبسيط العمليات، توحيد المصطلحات، رأس المال العامل | `references/simplification-tools.md` |
| `accelerate-cycle-time` | cycle vs touch time, speed up turnaround, S&OP nerve center | تسريع زمن الدورة، تقليل الانتظار، العمل بالتوازي | `references/acceleration-playbook.md` |
| `automate-last` | am I ready to automate, agent blueprint, manual tent protocol | هل العملية جاهزة للأتمتة، مخطط وكيل ذكي | `references/automation-ladder.md`, `templates/BLUEPRINT.md` |
| `radical-rethink` | zero budget rethink, S/M/L/XL triage, fine-print audit | إعادة تفكير جذرية، ميزانية صفر، فحص الوعد والواقع | `references/radical-rethink-patterns.md` |
| `expand-product-experience` | full customer journey, recurring revenue, "is it fun?" | رحلة العميل الكاملة، الإيرادات المتكررة، تجربة المنتج | `references/lifecycle-and-recurring.md` |
| `weekly-cadence` | weekly review, wrong variable, monthly scorecard, AI Ninjas | الإيقاع الأسبوعي، المتغير الخاطئ، فريق بناء سريع | `references/cadence-and-ninjas.md`, `templates/monthly-scorecard.md` |
| `dogfood-audit` | mystery shop, YouTube Doctrine, front-line magic question | تسوق خفي، قاعدة يوتيوب، تجربة المنتج كعميل | `references/dogfood-protocol.md` |
| `moat-survival-review` | shakeout moat, stale breakthroughs, recurring flywheel | الميزة التنافسية، تجديد المعايير، مراجعة مستمرة | `references/shakeout-and-flywheel.md` |

## Bundled Python 3 Scripts (Zero External Dependencies)

- `skills/algorithm-engine/scripts/route_request.py "<text>"` — Routes EN/AR requests to the matching primary and supporting skills.
- `skills/algorithm-engine/scripts/render_map.py <map.json> --out-dir <dir>` — Validates Automation Map JSON and outputs `automation-map.md` and `automation-map.html`.
- `skills/simplify-optimize/scripts/cash_velocity.py --current-days 15 --target-days 5 --daily-cogs 10000` — Computes working capital freed and adjusted runway.
- `skills/accelerate-cycle-time/scripts/cycle_time_audit.py <stages.json>` — Computes cycle time, touch time, PCE%, #1 bottleneck, and 4-week +50% targets.
- `skills/automate-last/scripts/readiness_gate.py [flags]` — Evaluates Step 5 readiness verdict, data authorization hold, survival mode, and Rung 4 promotion gate.
