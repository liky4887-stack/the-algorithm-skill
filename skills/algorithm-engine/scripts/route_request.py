#!/usr/bin/env python3
"""Route a plain-language request (English or Arabic) to the right Algorithm skill."""

from __future__ import annotations

import json
import sys
from typing import Any

ROUTES: list[dict[str, Any]] = [
    {
        "skill": "incentive-bottleneck-check",
        "keywords": [
            "incentive", "commission", "backlog", "pileup", "pile up", "unfollowed",
            "leads piling", "cash runway", "payable", "inventory piling", "sales drop",
            "حوافز", "عمولة", "تراكم", "مخزون متكدس", "عملاء بدون متابعة", "سيولة",
        ],
        "reason": "Check upstream pileups, incentive misalignment, and adjusted cash runway first.",
    },
    {
        "skill": "question-requirements",
        "keywords": [
            "why do we", "who made this rule", "regulation", "policy", "compliance habit",
            "impossible", "one-size-fits-all", "one size fits all", "requirement", "norm",
            "approval rule", "supplier rule", "قانون", "قاعدة", "متطلب", "مستحيل", "لماذا نفعل",
        ],
        "reason": "Trace rules to real law/physics vs. habits, boilerplate, or unverified norms.",
    },
    {
        "skill": "delete-steps",
        "keywords": [
            "cut steps", "delete step", "too many steps", "clicks", "form", "choice overload",
            "check wait", "unnecessary", "onboarding paperwork", "remove step", "nastiest moment",
            "حذف خطوات", "تقليل الخطوات", "خطوات زائدة", "نقرات", "ازدحام خيارات",
        ],
        "reason": "Remove every step the customer does not pay for before optimizing.",
    },
    {
        "skill": "simplify-optimize",
        "keywords": [
            "simplify", "manual", "training", "onboarding course", "free text", "babel",
            "taxonomy", "standardize", "repeatab", "cash velocity", "working capital",
            "تبسيط", "توحيد", "تدريب طويل", "معايير", "رأس المال العامل", "قابل للتكرار",
        ],
        "reason": "Defeat accretion and turn survivors into one clear, repeatable standard.",
    },
    {
        "skill": "accelerate-cycle-time",
        "keywords": [
            "slow", "takes so long", "cycle time", "touch time", "wait time", "bottleneck",
            "lead time", "parallel", "concurrent", "turnaround", "s&op", "vehicle plan",
            "بطيء", "زمن الدورة", "وقت الانتظار", "عنق الزجاجة", "تسريع", "بالتوازي",
        ],
        "reason": "Measure cycle vs. touch time, remove waits, and run steps concurrently.",
    },
    {
        "skill": "automate-last",
        "keywords": [
            "should i automate", "ready to automate", "build an agent", "rung", "zapier",
            "no-code", "manual first", "blueprint", "automation gate", "robot", "alien dreadnought",
            "أتمتة هذا", "بناء وكيل", "جاهز للأتمتة", "سلم الأتمتة", "يدويا أولا",
        ],
        "reason": "Gate automation readiness on Steps 1-4, manual mastery, and data safety.",
    },
    {
        "skill": "radical-rethink",
        "keywords": [
            "rethink", "cannot afford", "can't afford", "too expensive", "triage",
            "heuristic", "supercycle", "fine print", "new model", "10x", "reinvent",
            "إعادة تفكير", "لا نملك ميزانية", "تجاوز التكلفة", "فرز", "نموذج جديد",
        ],
        "reason": "Combine all 5 steps to invent a fundamentally different operating model.",
    },
    {
        "skill": "expand-product-experience",
        "keywords": [
            "entire journey", "customer experience", "recurring revenue", "subscription",
            "insurance", "charging", "ecosystem", "is it fun", "adjacent", "lifecycle",
            "رحلة العميل", "تجربة العميل", "إيرادات متكررة", "اشتراك", "توسيع المنتج",
        ],
        "reason": "Broaden product scope to the customer's full journey and recurring value.",
    },
    {
        "skill": "weekly-cadence",
        "keywords": [
            "weekly cadence", "tuesday", "accountability", "urgency", "stage gate",
            "kill bet", "ninja", "executive meeting", "status meeting", "priorities this week",
            "إيقاع أسبوعي", "اجتماع أسبوعي", "مساءلة", "استعجال", "أولويات الأسبوع",
        ],
        "reason": "Focus weekly leadership review on 2-3 critical problems with one owner each.",
    },
    {
        "skill": "dogfood-audit",
        "keywords": [
            "dog food", "dogfood", "mystery shop", "walk my funnel", "20 percent rule",
            "youtube doctrine", "use my own product", "store visit", "competitor test",
            "تجربة منتجي", "تسوق سري", "فحص المسار", "قاعدة 20", "اختبار المنافس",
        ],
        "reason": "Audit real customer and competitor experience firsthand for instant feedback.",
    },
    {
        "skill": "moat-survival-review",
        "keywords": [
            "moat", "survival", "differenti", "ai wave", "disruption", "vertical integration",
            "competitive advantage", "next cycle", "stale norm", "what's next",
            "خندق تنافسي", "بقاء", "تمييز", "ميزة تنافسية", "موجة الذكاء",
        ],
        "reason": "Re-evaluate business model differentiation and schedule the next Algorithm loop.",
    },
]


def route(text: str) -> dict[str, Any]:
    normalized = text.lower()
    scored: list[tuple[int, dict[str, Any], list[str]]] = []
    for entry in ROUTES:
        hits = [kw for kw in entry["keywords"] if kw in normalized]
        if hits:
            scored.append((len(hits), entry, hits))

    scored.sort(key=lambda item: item[0], reverse=True)
    if not scored:
        return {
            "primary_skill": "algorithm-engine",
            "mode": "whole_business_or_single_process",
            "reason": "Broad or multi-step request; start with full Algorithm Engine orchestration.",
            "secondary_skills": ["incentive-bottleneck-check", "question-requirements", "delete-steps"],
            "matched_signals": [],
        }

    top_count, top_entry, top_hits = scored[0]
    secondary = [item[1]["skill"] for item in scored[1:3]]
    return {
        "primary_skill": top_entry["skill"],
        "mode": "specialist_route",
        "reason": top_entry["reason"],
        "secondary_skills": secondary,
        "matched_signals": top_hits,
        "confidence": "high" if top_count >= 2 else "medium",
    }


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 route_request.py \"<request text>\"", file=sys.stderr)
        return 2
    result = route(" ".join(sys.argv[1:]))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
