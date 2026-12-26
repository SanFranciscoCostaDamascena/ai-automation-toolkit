"""Refinement planning for recipes that are still short or experimental."""

from __future__ import annotations


_HEROES = [
    "one_button_start",
    "autonomous_by_exception_decision",
    "autonomous_by_exception_plan",
    "disability_assistance_plan",
    "store_attendant_robot_plan",
    "supermarket_expiry_check",
    "organize_files_plan",
    "split_expense",
    "audit_hash_chain",
    "recipe_contract_check",
]

_PRIORITY_WORDS = (
    "disability", "accessibility", "store", "robot", "humanoid",
    "hospital", "vehicle", "prison", "language", "safety", "emergency",
)


def hero_refinement_plan() -> dict:
    """The order and evidence required to deepen hero recipes."""
    return {
        "ok": True,
        "escalate": False,
        "heroes": list(_HEROES),
        "each_hero_needs": [
            "plain-language promise and explicit non-goals",
            "worked example with realistic input and output",
            "rare cases, invalid input and unknown-outcome handling",
            "accessibility path: voice, text, captions and local sign language",
            "autonomous-by-exception green/yellow/red behavior",
            "rollback or safe-stop path",
            "adversarial tests and independent review",
            "demo or simulator a non-programmer can try",
        ],
        "promotion_rule": "experimental becomes preview only with examples, deeper tests and review; stable requires real-user evidence",
    }


def recipe_refinement_queue(recipes: list[dict]) -> dict:
    """Rank recipe metadata for refinement without running any recipe."""
    queue = []
    for recipe in recipes or []:
        name = str(recipe.get("name", ""))
        if not name:
            continue
        score = 0
        reasons = []
        if name in _HEROES:
            score += 50
            reasons.append("hero")
        if recipe.get("maturity") == "experimental":
            score += 20
            reasons.append("experimental")
        if recipe.get("risk") in ("R3", "R4"):
            score += 20
            reasons.append("higher_risk")
        if any(word in name for word in _PRIORITY_WORDS):
            score += 10
            reasons.append("priority_domain")
        if "language_pack" in name:
            score += 10
            reasons.append("needs_real_phrases_and_native_review")
        queue.append({"name": name, "score": score, "reasons": reasons})
    queue.sort(key=lambda item: (-item["score"], item["name"]))
    return {
        "ok": True,
        "escalate": False,
        "total": len(queue),
        "queue": queue,
        "rule": "deepen heroes and higher-risk recipes before adding more shallow recipes",
    }
