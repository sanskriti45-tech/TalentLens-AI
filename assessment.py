"""
TalentLens AI – Assessment Page
30-question talent assessment with progress tracking and session state persistence.
"""

import streamlit as st
from typing import Dict

# ── Question Bank ─────────────────────────────────────────────────────────────
# 30 questions: 5 per domain × 6 domains
QUESTIONS: Dict[int, Dict] = {
    # ── Analytical Thinking (Q0–Q4) ──
    0:  {"domain": "Analytical Thinking", "text": "I enjoy breaking down complex problems into smaller, manageable parts."},
    1:  {"domain": "Analytical Thinking", "text": "I naturally look for patterns and trends in data or information."},
    2:  {"domain": "Analytical Thinking", "text": "I prefer decisions backed by evidence rather than gut feeling."},
    3:  {"domain": "Analytical Thinking", "text": "I find it satisfying to analyse situations logically before acting."},
    4:  {"domain": "Analytical Thinking", "text": "I enjoy solving puzzles, riddles, or brain-teasers in my free time."},

    # ── Creativity (Q5–Q9) ──
    5:  {"domain": "Creativity", "text": "I frequently come up with novel ideas that others find surprising or original."},
    6:  {"domain": "Creativity", "text": "I enjoy expressing myself through art, writing, music, or design."},
    7:  {"domain": "Creativity", "text": "I often think of multiple solutions to a problem, even unconventional ones."},
    8:  {"domain": "Creativity", "text": "I find beauty in unexpected places and approach life with curiosity."},
    9:  {"domain": "Creativity", "text": "I can easily imagine how things could be different or better than they currently are."},

    # ── Communication (Q10–Q14) ──
    10: {"domain": "Communication", "text": "I can explain complex ideas clearly to people with different levels of knowledge."},
    11: {"domain": "Communication", "text": "I enjoy having meaningful conversations and actively listen to others."},
    12: {"domain": "Communication", "text": "I feel confident speaking in front of groups or presenting ideas publicly."},
    13: {"domain": "Communication", "text": "I adapt my communication style depending on my audience."},
    14: {"domain": "Communication", "text": "I am comfortable writing emails, reports, or articles to convey information."},

    # ── Leadership (Q15–Q19) ──
    15: {"domain": "Leadership", "text": "I naturally step up to lead when a group needs direction or structure."},
    16: {"domain": "Leadership", "text": "I enjoy motivating and encouraging others to achieve their goals."},
    17: {"domain": "Leadership", "text": "I am comfortable making decisions that affect other people."},
    18: {"domain": "Leadership", "text": "I take responsibility when things go wrong rather than deflecting blame."},
    19: {"domain": "Leadership", "text": "I have a clear vision of where I want to go and inspire others to follow."},

    # ── Problem Solving (Q20–Q24) ──
    20: {"domain": "Problem Solving", "text": "When I encounter an obstacle, I persistently look for ways around it."},
    21: {"domain": "Problem Solving", "text": "I stay calm and focused when dealing with unexpected challenges."},
    22: {"domain": "Problem Solving", "text": "I enjoy researching and experimenting to find solutions others haven't tried."},
    23: {"domain": "Problem Solving", "text": "I can quickly identify the root cause of a problem rather than just its symptoms."},
    24: {"domain": "Problem Solving", "text": "I proactively anticipate potential problems before they occur."},

    # ── Technical Aptitude (Q25–Q29) ──
    25: {"domain": "Technical Aptitude", "text": "I enjoy working with technology, software, or digital tools."},
    26: {"domain": "Technical Aptitude", "text": "I can quickly learn to use new software applications or platforms."},
    27: {"domain": "Technical Aptitude", "text": "I find technical documentation, tutorials, or how-to guides easy to follow."},
    28: {"domain": "Technical Aptitude", "text": "I enjoy understanding how technical systems or machines work under the hood."},
    29: {"domain": "Technical Aptitude", "text": "I am comfortable with mathematics, logic, or quantitative reasoning."},
}

ANSWER_OPTIONS = [
    "Strongly Agree",
    "Agree",
    "Neutral",
    "Disagree",
    "Strongly Disagree",
]

DOMAIN_COLORS = {
    "Analytical Thinking": "#6C63FF",
    "Creativity":          "#FF6584",
    "Communication":       "#43E6C5",
    "Leadership":          "#FFB347",
    "Problem Solving":     "#A78BFA",
    "Technical Aptitude":  "#34D399",
}

DOMAIN_ICONS = {
    "Analytical Thinking": "🧠",
    "Creativity":          "🎨",
    "Communication":       "💬",
    "Leadership":          "👑",
    "Problem Solving":     "🔧",
    "Technical Aptitude":  "💻",
}


def _init_session() -> None:
    """Initialise session state keys for the assessment."""
    if "answers" not in st.session_state:
        st.session_state.answers = {}
    if "assessment_complete" not in st.session_state:
        st.session_state.assessment_complete = False
    if "current_section" not in st.session_state:
        st.session_state.current_section = 0


def _count_answered() -> int:
    """Return the number of questions that have been answered."""
    return len([v for v in st.session_state.answers.values() if v])


def show() -> None:
    """Render the Assessment page."""
    _init_session()

    # ── Header ────────────────────────────────────────────────────────────────
    st.markdown(
        """
        <div style="margin-bottom:1.5rem;">
            <h1 style="
                font-size:2.2rem; font-weight:800;
                background:linear-gradient(135deg,#6C63FF,#43E6C5);
                -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                background-clip:text; margin:0;
            ">📝 Talent Assessment</h1>
            <p style="color:#8888AA; margin:0.4rem 0 0; font-size:0.95rem;">
                Answer all 30 questions honestly to get the most accurate results.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Progress Bar ──────────────────────────────────────────────────────────
    answered = _count_answered()
    total = len(QUESTIONS)
    progress = answered / total

    st.markdown(
        f"""
        <div style="
            display:flex; justify-content:space-between; align-items:center;
            margin-bottom:0.4rem;
        ">
            <span style="color:#8888AA; font-size:0.85rem;">Progress</span>
            <span style="color:#6C63FF; font-weight:700; font-size:0.9rem;">
                {answered} / {total} answered
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.progress(progress)

    if answered == total:
        st.success("✅ All questions answered! Click **Submit Assessment** below.")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Domain Sections ───────────────────────────────────────────────────────
    domains_order = [
        "Analytical Thinking",
        "Creativity",
        "Communication",
        "Leadership",
        "Problem Solving",
        "Technical Aptitude",
    ]

    domain_questions: Dict[str, list] = {d: [] for d in domains_order}
    for idx, q in QUESTIONS.items():
        domain_questions[q["domain"]].append((idx, q["text"]))

    for domain in domains_order:
        color = DOMAIN_COLORS[domain]
        icon  = DOMAIN_ICONS[domain]
        qs    = domain_questions[domain]

        # Count answered in this domain
        domain_answered = sum(
            1 for idx, _ in qs if st.session_state.answers.get(idx)
        )

        with st.expander(
            f"{icon}  {domain}  ·  {domain_answered}/{len(qs)} answered",
            expanded=(domain_answered < len(qs)),
        ):
            st.markdown(
                f"""
                <div style="
                    height:3px;
                    background:linear-gradient(90deg,{color},transparent);
                    border-radius:2px;
                    margin-bottom:1.2rem;
                "></div>
                """,
                unsafe_allow_html=True,
            )

            for idx, text in qs:
                q_num = idx + 1

                st.markdown(
                    f"""
                    <div style="
                        background:rgba(255,255,255,0.03);
                        border-left:3px solid {color};
                        border-radius:0 8px 8px 0;
                        padding:0.8rem 1rem;
                        margin-bottom:0.4rem;
                    ">
                        <span style="color:{color}; font-weight:700; font-size:0.8rem;">Q{q_num}</span>
                        <span style="color:#E8E8F0; margin-left:0.5rem; font-size:0.95rem;">{text}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                current_answer = st.session_state.answers.get(idx, None)
                default_index  = (
                    ANSWER_OPTIONS.index(current_answer)
                    if current_answer in ANSWER_OPTIONS
                    else None
                )

                answer = st.radio(
                    label=f"q_{idx}",
                    options=ANSWER_OPTIONS,
                    index=default_index,
                    horizontal=True,
                    key=f"radio_{idx}",
                    label_visibility="collapsed",
                )

                if answer:
                    st.session_state.answers[idx] = answer

                st.markdown("<div style='margin-bottom:0.75rem;'></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Submit ────────────────────────────────────────────────────────────────
    col_l, col_c, col_r = st.columns([1, 2, 1])
    with col_c:
        submit_clicked = st.button(
            "🎯  Submit Assessment",
            use_container_width=True,
            key="submit_assessment",
            disabled=(answered < total),
        )

    if answered < total:
        remaining = total - answered
        st.markdown(
            f"""
            <p style="text-align:center; color:#FF6584; font-size:0.85rem; margin-top:0.5rem;">
                ⚠️ Please answer all {remaining} remaining question(s) to submit.
            </p>
            """,
            unsafe_allow_html=True,
        )

    if submit_clicked and answered == total:
        # ── Compute scores ────────────────────────────────────────────────────
        from core.scoring import calculate_scores
        scores = calculate_scores(st.session_state.answers)
        st.session_state.scores = scores
        st.session_state.assessment_complete = True

        # ── Celebration ───────────────────────────────────────────────────────
        st.balloons()
        st.success(
            "🎉 Assessment complete! Your results are ready. "
            "Head to the **Dashboard** to see your talent profile."
        )
        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("📊  View Dashboard", use_container_width=True, key="go_dashboard"):
                st.session_state.current_page = "Dashboard"
                st.rerun()
        with col2:
            if st.button("🤖  View AI Analysis", use_container_width=True, key="go_ai"):
                st.session_state.current_page = "AI Analysis"
                st.rerun()
