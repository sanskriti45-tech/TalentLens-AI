"""
TalentLens AI – Career Mapping Engine
Maps talent domain scores to career compatibility percentages
and returns ranked career recommendations.
"""

from typing import Dict, List, Tuple


# ── Career Profiles ───────────────────────────────────────────────────────────
# Each career has a weight vector across the 6 talent domains.
# Weights sum to 1.0 and reflect the importance of each domain for that career.
CAREER_PROFILES: Dict[str, Dict] = {
    "Software Engineer": {
        "icon": "💻",
        "weights": {
            "Analytical Thinking": 0.30,
            "Technical Aptitude":  0.35,
            "Problem Solving":     0.20,
            "Creativity":          0.05,
            "Communication":       0.05,
            "Leadership":          0.05,
        },
        "description": (
            "Software Engineers design, build, and maintain software systems. "
            "They combine analytical thinking with technical skills to solve "
            "complex computational problems and ship reliable products."
        ),
        "required_skills": [
            "Python / JavaScript / Java",
            "Data Structures & Algorithms",
            "System Design",
            "Version Control (Git)",
            "Cloud Platforms (AWS / GCP)",
        ],
        "avg_salary": "$110,000 – $160,000",
        "growth": "25% (Much faster than average)",
    },
    "Data Scientist": {
        "icon": "📊",
        "weights": {
            "Analytical Thinking": 0.35,
            "Technical Aptitude":  0.30,
            "Problem Solving":     0.20,
            "Creativity":          0.05,
            "Communication":       0.05,
            "Leadership":          0.05,
        },
        "description": (
            "Data Scientists extract insights from large datasets using statistical "
            "analysis, machine learning, and data visualisation to drive data-informed "
            "decisions across industries."
        ),
        "required_skills": [
            "Python / R / SQL",
            "Machine Learning",
            "Statistics & Probability",
            "Data Visualisation (Plotly, Tableau)",
            "Big Data Tools (Spark, Hadoop)",
        ],
        "avg_salary": "$100,000 – $155,000",
        "growth": "36% (Explosive growth)",
    },
    "Product Manager": {
        "icon": "🎯",
        "weights": {
            "Communication":       0.25,
            "Leadership":          0.25,
            "Analytical Thinking": 0.20,
            "Problem Solving":     0.15,
            "Creativity":          0.10,
            "Technical Aptitude":  0.05,
        },
        "description": (
            "Product Managers bridge business, design, and engineering. They define "
            "product vision, prioritise features, align stakeholders, and guide "
            "cross-functional teams to build impactful products."
        ),
        "required_skills": [
            "Product Strategy & Roadmapping",
            "Agile / Scrum Methodologies",
            "Data Analysis",
            "Stakeholder Communication",
            "User Research & Empathy",
        ],
        "avg_salary": "$105,000 – $150,000",
        "growth": "10% (Faster than average)",
    },
    "UI/UX Designer": {
        "icon": "🎨",
        "weights": {
            "Creativity":          0.35,
            "Communication":       0.25,
            "Analytical Thinking": 0.15,
            "Problem Solving":     0.15,
            "Technical Aptitude":  0.05,
            "Leadership":          0.05,
        },
        "description": (
            "UI/UX Designers craft intuitive, accessible, and visually compelling "
            "digital experiences. They balance aesthetics with usability, conducting "
            "user research and iterating on designs based on feedback."
        ),
        "required_skills": [
            "Figma / Adobe XD / Sketch",
            "User Research & Testing",
            "Interaction Design",
            "Prototyping & Wireframing",
            "Design Systems",
        ],
        "avg_salary": "$75,000 – $120,000",
        "growth": "13% (Faster than average)",
    },
    "Teacher / Educator": {
        "icon": "📚",
        "weights": {
            "Communication":       0.35,
            "Leadership":          0.20,
            "Creativity":          0.20,
            "Analytical Thinking": 0.10,
            "Problem Solving":     0.10,
            "Technical Aptitude":  0.05,
        },
        "description": (
            "Educators inspire, guide, and empower learners of all ages. "
            "They design curricula, deliver engaging lessons, and adapt teaching "
            "methods to diverse learning styles and needs."
        ),
        "required_skills": [
            "Curriculum Design",
            "Classroom Management",
            "Active Listening & Empathy",
            "Public Speaking",
            "Ed-Tech Tools",
        ],
        "avg_salary": "$45,000 – $80,000",
        "growth": "5% (Average)",
    },
    "Entrepreneur": {
        "icon": "🚀",
        "weights": {
            "Leadership":          0.25,
            "Creativity":          0.25,
            "Problem Solving":     0.20,
            "Communication":       0.15,
            "Analytical Thinking": 0.10,
            "Technical Aptitude":  0.05,
        },
        "description": (
            "Entrepreneurs identify market opportunities, build ventures from scratch, "
            "and inspire teams to execute a vision. They thrive on ambiguity and are "
            "driven by a desire to create meaningful impact."
        ),
        "required_skills": [
            "Business Model Design",
            "Fundraising & Pitching",
            "Team Building & Leadership",
            "Market Research",
            "Financial Literacy",
        ],
        "avg_salary": "Variable – High upside",
        "growth": "Unlimited (Self-driven)",
    },
}


def calculate_career_matches(scores: Dict[str, float]) -> List[Tuple[str, float, Dict]]:
    """
    Calculate career compatibility scores and return sorted recommendations.

    Uses a weighted dot-product of normalised talent scores against each
    career's domain weight profile.

    Args:
        scores: Domain name → percentage score (0–100).

    Returns:
        List of (career_name, match_percentage, career_info) tuples,
        sorted descending by match percentage.
    """
    results: List[Tuple[str, float, Dict]] = []

    for career, profile in CAREER_PROFILES.items():
        weights = profile["weights"]
        weighted_sum = 0.0
        weight_total = 0.0

        for domain, weight in weights.items():
            domain_score = scores.get(domain, 50.0) / 100.0  # normalise 0–1
            weighted_sum += domain_score * weight
            weight_total += weight

        # Normalise to percentage and apply a mild scaling boost
        raw_match = (weighted_sum / weight_total) * 100
        # Scale: map [40, 100] → [50, 99] for display appeal
        match_pct = min(99, max(30, round(50 + (raw_match - 50) * 0.9, 1)))

        results.append((career, match_pct, profile))

    # Sort by match percentage descending
    results.sort(key=lambda x: x[1], reverse=True)
    return results


def get_top_careers(scores: Dict[str, float], top_n: int = 5) -> List[Tuple[str, float, Dict]]:
    """
    Return the top N career recommendations.

    Args:
        scores:  Domain score dictionary.
        top_n:   Number of careers to return (default 5).

    Returns:
        Top N (career_name, match_percentage, career_info) tuples.
    """
    all_matches = calculate_career_matches(scores)
    return all_matches[:top_n]


def get_best_career(scores: Dict[str, float]) -> Tuple[str, float, Dict]:
    """
    Return the single best-matching career.

    Args:
        scores: Domain score dictionary.

    Returns:
        (career_name, match_percentage, career_info) for top match.
    """
    return get_top_careers(scores, top_n=1)[0]
