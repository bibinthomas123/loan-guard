"""
analyzer.py
-----------
Core detection engine. Uses two complementary approaches:

1. Rule-based pattern matching — catches known predatory language with regex
2. Zero-shot classification (facebook/bart-large-mnli) — catches novel phrasing
   the rules might miss.

Both signals are fused into a unified list of findings.
"""

import re
import streamlit as st
from transformers import pipeline
from utils.explainer import CLAUSE_EXPLANATIONS

# ── Sensitivity thresholds ────────────────────────────────────────────────────
SENSITIVITY_THRESHOLD = {"Low": 0.85, "Medium": 0.70, "High": 0.55}

# ── Predatory clause patterns ─────────────────────────────────────────────────
# Each entry: (clause_type, severity, regex_pattern)
PATTERNS = [
    # --- High risk ---
    (
        "Balloon Payment",
        "high",
        r"balloon\s+payment|lump.sum\s+payment\s+due|full\s+balance\s+due\s+at\s+(?:end|maturity|term)",
    ),
    (
        "Prepayment Penalty",
        "high",
        r"prepayment\s+penalt(?:y|ies)|early\s+(?:repayment|payoff)\s+(?:fee|charge|penalt)|penalty\s+for\s+paying\s+(?:early|ahead)",
    ),
    (
        "Confession of Judgment",
        "high",
        r"confession\s+of\s+judgment|cognovit|warrant\s+of\s+attorney|hereby\s+authorizes?\s+judgment",
    ),
    (
        "Wage Assignment",
        "high",
        r"wage\s+assignment|assign(?:ment)?\s+of\s+(?:wages|salary|earnings|paycheck)|garnish(?:ment)?\s+of\s+wages",
    ),
    (
        "Mandatory Arbitration",
        "high",
        r"mandatory\s+arbitration|waive(?:r|s)?\s+(?:your\s+)?right\s+to\s+(?:a\s+)?(?:jury\s+)?trial|binding\s+arbitration\s+clause|class\s+action\s+waiver",
    ),
    (
        "Excessive Interest Rate (APR > 36%)",
        "high",
        r"annual\s+percentage\s+rate\s+(?:of\s+)?(\d{2,3}(?:\.\d+)?)\s*%|apr\s*(?:of\s+|:\s*)(\d{2,3}(?:\.\d+)?)\s*%",
    ),
    (
        "Automatic Loan Renewal",
        "high",
        r"automatically\s+renew(?:s|ed)?|auto(?:matic)?\s+rollover|loan\s+(?:shall|will|may)\s+(?:be\s+)?roll(?:ed)?\s+over",
    ),

    # --- Medium risk ---
    (
        "Variable Interest Rate (No Cap)",
        "medium",
        r"variable\s+(?:interest\s+)?rate|adjustable\s+rate|floating\s+(?:interest\s+)?rate|rate\s+(?:may|can|will)\s+(?:increase|change|adjust|fluctuate)",
    ),
    (
        "Single-Premium Credit Insurance",
        "medium",
        r"single.premium\s+(?:credit\s+)?insurance|credit\s+life\s+insurance\s+(?:premium\s+)?(?:financed|added|included)",
    ),
    (
        "Hidden Origination / Processing Fees",
        "medium",
        r"origination\s+fee|processing\s+fee|administrative\s+(?:fee|charge)|documentation\s+fee|(?:fees?\s+and\s+charges?\s+)?(?:include|including)\s+but\s+not\s+limited\s+to",
    ),
    (
        "Negative Amortization",
        "medium",
        r"negative\s+amortization|deferred\s+interest|unpaid\s+interest\s+(?:added|capitalized|added\s+to\s+principal)|principal\s+(?:balance\s+)?may\s+increase",
    ),
    (
        "Yield Spread Premium",
        "medium",
        r"yield\s+spread\s+premium|broker\s+(?:fee|compensation)\s+paid\s+by\s+lender|lender.paid\s+compensation",
    ),
    (
        "Acceleration Clause (Aggressive)",
        "medium",
        r"entire\s+(?:loan\s+)?balance\s+(?:shall\s+become|becomes?|is)\s+immediately\s+due|accelerat(?:e|ion)\s+(?:clause|provision)|demand\s+(?:the\s+)?full\s+(?:repayment|balance)",
    ),

    # --- Low risk (worth flagging but not necessarily predatory) ---
    (
        "Late Payment Fee",
        "low",
        r"late\s+(?:payment\s+)?(?:fee|charge|penalty)|payment\s+received\s+after\s+\d+\s+days",
    ),
    (
        "Cross-Default Clause",
        "low",
        r"cross.default|default\s+on\s+(?:any\s+)?other\s+(?:loan|obligation|agreement)\s+(?:shall|will|may)\s+constitute",
    ),
    (
        "Unilateral Contract Modification",
        "low",
        r"lender\s+(?:may|reserves?\s+the\s+right\s+to|can)\s+(?:modify|change|amend|alter)\s+(?:the\s+)?(?:terms|conditions|agreement)\s+(?:at\s+any\s+time|without\s+notice)",
    ),
]

# ── Zero-shot labels for transformer model ────────────────────────────────────
ZERO_SHOT_LABELS = [
    "predatory loan clause",
    "hidden fee or penalty",
    "unfair arbitration clause",
    "excessive interest rate",
    "standard loan term",
]


@st.cache_resource(show_spinner=False)
def _load_zero_shot():
    return pipeline(
        "zero-shot-classification",
        model="facebook/bart-large-mnli",
        device=-1,  # CPU
    )


def _sentence_split(text: str) -> list[str]:
    """Split document into sentences for clause-level analysis."""
    sentences = re.split(r'(?<=[.!?])\s+|\n{2,}', text)
    # Group into ~3-sentence windows for context
    windows = []
    for i in range(0, len(sentences), 3):
        window = " ".join(sentences[i:i+3]).strip()
        if len(window) > 40:
            windows.append(window)
    return windows


def _rule_based_scan(text: str) -> list[dict]:
    """Return findings from regex patterns."""
    findings = []
    text_lower = text.lower()

    for clause_type, severity, pattern in PATTERNS:
        matches = list(re.finditer(pattern, text_lower))
        if matches:
            # Grab surrounding context for display
            match = matches[0]
            start = max(0, match.start() - 80)
            end   = min(len(text), match.end() + 200)
            snippet = text[start:end].strip()

            # Special case: APR > 36% check
            if clause_type.startswith("Excessive Interest"):
                rate = _extract_rate(text_lower)
                if rate and rate < 36:
                    continue   # Rate exists but isn't excessive
                if not rate:
                    continue   # Pattern matched but no parseable rate

            info = CLAUSE_EXPLANATIONS.get(clause_type, {})
            findings.append({
                "clause_type":   clause_type,
                "severity":      severity,
                "matched_text":  snippet,
                "explanation":   info.get("explanation", "This clause may not be in your best interest."),
                "recommendation":info.get("recommendation", "Consult a financial advisor before signing."),
                "source":        "rule",
                "confidence":    1.0,
            })

    return findings


def _extract_rate(text: str) -> float | None:
    """Try to parse an APR percentage from text."""
    matches = re.findall(r'(?:apr|annual percentage rate)[^\d]*(\d{1,3}(?:\.\d+)?)\s*%', text)
    if matches:
        return float(matches[0])
    return None


def _zero_shot_scan(text: str, threshold: float) -> list[dict]:
    """Return findings from zero-shot classification on text windows."""
    classifier = _load_zero_shot()
    windows    = _sentence_split(text)
    findings   = []

    predatory_labels = {
        "predatory loan clause",
        "hidden fee or penalty",
        "unfair arbitration clause",
        "excessive interest rate",
    }

    for window in windows[:60]:  # Cap at 60 windows for speed
        result = classifier(window, candidate_labels=ZERO_SHOT_LABELS, multi_label=False)
        top_label = result["labels"][0]
        top_score = result["scores"][0]

        if top_label in predatory_labels and top_score >= threshold:
            severity = "high" if top_score >= 0.85 else "medium" if top_score >= 0.70 else "low"
            info = CLAUSE_EXPLANATIONS.get("Generic Predatory Clause", {})
            findings.append({
                "clause_type":   f"Suspicious Clause ({top_label.title()})",
                "severity":      severity,
                "matched_text":  window,
                "explanation":   info.get("explanation", f"AI flagged this as a '{top_label}' with {top_score:.0%} confidence."),
                "recommendation":info.get("recommendation", "Have a lawyer or financial advisor review this section."),
                "source":        "zero_shot",
                "confidence":    round(top_score, 3),
            })

    return findings


def _deduplicate(findings: list[dict]) -> list[dict]:
    """Remove near-duplicate findings (same clause_type or very similar text)."""
    seen_types = set()
    unique = []
    for f in findings:
        key = f["clause_type"].lower()[:30]
        if key not in seen_types:
            seen_types.add(key)
            unique.append(f)
    return unique


def analyze_document(text: str, sensitivity: str = "Medium") -> list[dict]:
    """
    Full analysis pipeline. Returns a list of finding dicts sorted by severity.
    """
    threshold = SENSITIVITY_THRESHOLD[sensitivity]

    # Step 1: Rule-based (fast, deterministic)
    rule_findings = _rule_based_scan(text)

    # Step 2: Zero-shot (catches what rules miss)
    try:
        zs_findings = _zero_shot_scan(text, threshold)
    except Exception:
        zs_findings = []  # Gracefully degrade if model fails

    all_findings = _deduplicate(rule_findings + zs_findings)

    # Sort: high → medium → low
    order = {"high": 0, "medium": 1, "low": 2, "safe": 3}
    return sorted(all_findings, key=lambda x: order.get(x["severity"], 3))