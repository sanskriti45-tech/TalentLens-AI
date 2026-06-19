"""
TalentLens AI – Scoring Engine
Converts raw Likert-scale answers into percentage scores for each talent domain.
"""

from typing import Dict, List


# ── Likert Scale Mapping ───────────────────────────────────────────────────────
ANSWER_MAP: Dict[str, int] = {
    "Strongly Agree":    5,
    "Agree":             4,
    "Neutral":           3,
    "Disagree":          2,
    "Strongly Disagree": 1,
}

# ── Domain Definitions ────────────────────────────────────────────────────────
# Each domain has exactly 5 questions (indices into the global question list)
DOMAIN_QUESTION_INDICES: Dict[str, List[int]] = {
    "Analytical Thinking": [0,  1,  2,  3,  4],
    "Creativity":          [5,  6,  7,  8,  9],
    "Communication":       [10, 11, 12, 13, 14],
    "Leadership":          [15, 16, 17, 18, 19],
    "Problem Solving":     [20, 21, 22, 23, 24],
    "Technical Aptitude":  [25, 26, 27, 28, 29],
}

MAX_SCORE_PER_DOMAIN: int = 5 * 5  # 5 questions × max 5 points = 25


def calculate_scores(answers: Dict[int, str]) -> Dict[str, float]:
    """
    Calculate percentage scores for each talent domain.

    Args:
        answers: Mapping of question index → answer string
                 e.g. {0: "Agree", 1: "Strongly Agree", ...}

    Returns:
        Dictionary mapping domain name → percentage score (0–100).
    """
    scores: Dict[str, float] = {}

    for domain, indices in DOMAIN_QUESTION_INDICES.items():
        raw_total = 0
        for idx in indices:
            answer_text = answers.get(idx, "Neutral")
            raw_total += ANSWER_MAP.get(answer_text, 3)

        percentage = round((raw_total / MAX_SCORE_PER_DOMAIN) * 100, 1)
        scores[domain] = percentage

    return scores


def get_strongest_domain(scores: Dict[str, float]) -> str:
    """Return the domain with the highest score."""
    return max(scores, key=lambda k: scores[k])


def get_weakest_domain(scores: Dict[str, float]) -> str:
    """Return the domain with the lowest score."""
    return min(scores, key=lambda k: scores[k])


def get_score_level(score: float) -> str:
    """
    Map a percentage score to a descriptive level label.

    Args:
        score: Percentage score (0–100).

    Returns:
        Human-readable level string.
    """
    if score >= 85:
        return "Exceptional"
    elif score >= 70:
        return "Strong"
    elif score >= 55:
        return "Developing"
    elif score >= 40:
        return "Emerging"
    else:
        return "Foundational"


def get_score_color(score: float) -> str:
    """
    Return a hex color corresponding to the score level.

    Args:
        score: Percentage score (0–100).

    Returns:
        Hex color string.
    """
    if score >= 85:
        return "#43E6C5"   # teal – exceptional
    elif score >= 70:
        return "#6C63FF"   # purple – strong
    elif score >= 55:
        return "#FFB347"   # amber – developing
    elif score >= 40:
        return "#FF8C69"   # orange – emerging
    else:
        return "#FF6584"   # pink-red – foundational


def get_domain_icon(domain: str) -> str:
    """Return an emoji icon for a given talent domain."""
    icons = {
        "Analytical Thinking": "🧠",
        "Creativity":          "🎨",
        "Communication":       "💬",
        "Leadership":          "👑",
        "Problem Solving":     "🔧",
        "Technical Aptitude":  "💻",
    }
    return icons.get(domain, "⭐")
