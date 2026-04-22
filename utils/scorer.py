"""
scorer.py
---------
Computes a 0–100 risk score and risk level from a list of findings.
"""

SEVERITY_WEIGHTS = {"high": 25, "medium": 10, "low": 4}

RISK_LEVELS = {
    "critical": {
        "label":  "🔴 Critical Risk — Do NOT Sign",
        "bg":     "#fff0f0",
        "color":  "#c0392b",
        "advice": "This document contains multiple seriously predatory clauses. Signing it could lead to financial ruin. Seek legal help immediately.",
    },
    "high": {
        "label":  "🟠 High Risk — Seek Legal Review",
        "bg":     "#fff5ee",
        "color":  "#e67e22",
        "advice": "Several concerning clauses were detected. Do not sign without having a lawyer or financial advisor review the document.",
    },
    "medium": {
        "label":  "🟡 Medium Risk — Proceed with Caution",
        "bg":     "#fffbf0",
        "color":  "#d4ac0d",
        "advice": "Some unfavorable terms were found. Negotiate to remove or modify them before signing.",
    },
    "low": {
        "label":  "🟢 Low Risk — Looks Mostly Fair",
        "bg":     "#f0fff4",
        "color":  "#27ae60",
        "advice": "No major predatory clauses detected. Review flagged items and ensure you understand all terms.",
    },
}


def compute_risk_score(findings: list[dict]) -> tuple[int, str]:
    """
    Returns (score: int 0–100, level: str).
    Score increases with the number and severity of findings.
    """
    raw = sum(SEVERITY_WEIGHTS.get(f["severity"], 0) for f in findings)
    score = min(100, raw)

    if score >= 75:
        level = "critical"
    elif score >= 45:
        level = "high"
    elif score >= 20:
        level = "medium"
    else:
        level = "low"

    return score, level