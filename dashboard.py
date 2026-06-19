"""
TalentLens AI – Dashboard & AI Analysis Page
Displays talent score cards, a Plotly radar chart,
summary insights, and the Gemini AI analysis panel.
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from typing import Dict

from core.scoring import (
    get_strongest_domain,
    get_weakest_domain,
    get_score_level,
    get_score_color,
    get_domain_icon,
)


# ── Guard: check assessment complete ─────────────────────────────────────────
def _require_assessment() -> bool:
    """Show a prompt if the assessment hasn't been taken yet."""
    if not st.session_state.get("assessment_complete"):
        st.markdown(
            """
            <div style="
                text-align:center; padding:4rem 2rem;
                background:linear-gradient(135deg,rgba(108,99,255,0.1),rgba(255,101,132,0.05));
                border:1px solid rgba(108,99,255,0.25); border-radius:20px;
            ">
                <div style="font-size:4rem; margin-bottom:1rem;">🔒</div>
                <h2 style="color:#6C63FF; font-weight:700;">Assessment Required</h2>
                <p style="color:#8888AA; margin:0.5rem 0 1.5rem;">
                    Please complete the talent assessment first to view your results.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("📝  Take Assessment Now", use_container_width=False, key="go_assess_dash"):
            st.session_state.current_page = "Assessment"
            st.rerun()
        return False
    return True


# ── Radar Chart ───────────────────────────────────────────────────────────────
def _build_radar(scores: Dict[str, float]) -> go.Figure:
    """Build a Plotly radar / spider chart from domain scores."""
    domains  = list(scores.keys())
    values   = list(scores.values())

    # Close the polygon
    domains_closed = domains + [domains[0]]
    values_closed  = values  + [values[0]]

    fig = go.Figure()

    # Filled area
    fig.add_trace(
        go.Scatterpolar(
            r=values_closed,
            theta=domains_closed,
            fill="toself",
            fillcolor="rgba(108,99,255,0.2)",
            line=dict(color="#6C63FF", width=2.5),
            marker=dict(color="#43E6C5", size=8),
            name="Your Scores",
            hovertemplate="<b>%{theta}</b><br>Score: %{r:.1f}%<extra></extra>",
        )
    )

    # Ideal / reference line at 80%
    ideal_vals = [80] * len(domains) + [80]
    fig.add_trace(
        go.Scatterpolar(
            r=ideal_vals,
            theta=domains_closed,
            line=dict(color="rgba(255,101,132,0.4)", width=1.5, dash="dot"),
            name="Target (80%)",
            hoverinfo="skip",
        )
    )

    fig.update_layout(
        polar=dict(
            bgcolor="rgba(26,26,46,0.8)",
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                tickvals=[20, 40, 60, 80, 100],
                tickfont=dict(color="#8888AA", size=10),
                gridcolor="rgba(108,99,255,0.15)",
                linecolor="rgba(108,99,255,0.2)",
            ),
            angularaxis=dict(
                tickfont=dict(color="#E8E8F0", size=12, family="Inter"),
                gridcolor="rgba(108,99,255,0.15)",
                linecolor="rgba(108,99,255,0.2)",
            ),
        ),
        paper_bgcolor="rgba(15,15,26,0)",
        plot_bgcolor="rgba(15,15,26,0)",
        font=dict(color="#E8E8F0", family="Inter"),
        legend=dict(
            font=dict(color="#A0A0C0", size=11),
            bgcolor="rgba(26,26,46,0.8)",
            bordercolor="rgba(108,99,255,0.3)",
            borderwidth=1,
            x=1.1, y=1.0,
        ),
        margin=dict(l=60, r=100, t=60, b=60),
        height=450,
    )

    return fig


# ── Score Cards ───────────────────────────────────────────────────────────────
def _render_score_cards(scores: Dict[str, float]) -> None:
    """Render 6 talent score cards in a 3-column grid."""
    items   = list(scores.items())
    row1    = items[:3]
    row2    = items[3:]

    for row in [row1, row2]:
        cols = st.columns(3)
        for col, (domain, score) in zip(cols, row):
            color = get_score_color(score)
            level = get_score_level(score)
            icon  = get_domain_icon(domain)

            with col:
                st.markdown(
                    f"""
                    <div style="
                        background:linear-gradient(135deg,#1A1A2E,#16213E);
                        border:1px solid {color}44;
                        border-radius:16px;
                        padding:1.4rem;
                        text-align:center;
                        margin-bottom:1rem;
                        transition:all 0.3s;
                        box-shadow:0 6px 24px rgba(0,0,0,0.35);
                    ">
                        <div style="font-size:2rem; margin-bottom:0.5rem;">{icon}</div>
                        <div style="color:#8888AA; font-size:0.75rem; font-weight:600;
                                    text-transform:uppercase; letter-spacing:0.05em; margin-bottom:0.4rem;">
                            {domain}
                        </div>
                        <div style="
                            font-size:2.2rem; font-weight:900; color:{color};
                            line-height:1; margin-bottom:0.4rem;
                        ">{score:.0f}%</div>
                        <div style="
                            display:inline-block; padding:0.2rem 0.7rem;
                            background:{color}22; border:1px solid {color}55;
                            border-radius:999px; color:{color};
                            font-size:0.72rem; font-weight:700;
                        ">{level}</div>

                        <!-- Progress Bar -->
                        <div style="
                            background:rgba(255,255,255,0.08); border-radius:999px;
                            height:6px; margin-top:0.9rem; overflow:hidden;
                        ">
                            <div style="
                                width:{score}%; background:linear-gradient(90deg,{color},{color}88);
                                height:100%; border-radius:999px;
                            "></div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# ── Main Dashboard ─────────────────────────────────────────────────────────────
def show() -> None:
    """Render the Dashboard page."""
    if not _require_assessment():
        return

    scores   = st.session_state.scores
    strongest = get_strongest_domain(scores)
    weakest   = get_weakest_domain(scores)

    # ── Page Header ──────────────────────────────────────────────────────────
    st.markdown(
        """
        <h1 style="
            font-size:2.2rem; font-weight:800;
            background:linear-gradient(135deg,#6C63FF,#43E6C5);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;
            background-clip:text; margin-bottom:0.2rem;
        ">📊 Your Talent Dashboard</h1>
        <p style="color:#8888AA; margin:0 0 1.5rem; font-size:0.95rem;">
            A comprehensive view of your unique talent fingerprint.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # ── Top Summary Row ───────────────────────────────────────────────────────
    avg_score = sum(scores.values()) / len(scores)
    c1, c2, c3, c4 = st.columns(4)

    summary_items = [
        ("🏆", "Top Talent",      strongest,          "#43E6C5"),
        ("📈", "Avg. Score",      f"{avg_score:.1f}%", "#6C63FF"),
        ("🔧", "Growth Area",     weakest,             "#FF6584"),
        ("✅", "Domains Assessed","6 / 6",             "#FFB347"),
    ]

    for col, (icon, label, val, color) in zip([c1, c2, c3, c4], summary_items):
        with col:
            st.markdown(
                f"""
                <div style="
                    background:linear-gradient(135deg,{color}18,{color}08);
                    border:1px solid {color}44;
                    border-radius:14px; padding:1.2rem; text-align:center;
                    margin-bottom:1rem;
                ">
                    <div style="font-size:1.8rem;">{icon}</div>
                    <div style="color:#8888AA; font-size:0.72rem; font-weight:600;
                                text-transform:uppercase; margin:0.3rem 0 0.2rem;">{label}</div>
                    <div style="color:{color}; font-weight:800; font-size:1.05rem;">{val}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Score Cards & Radar ───────────────────────────────────────────────────
    left_col, right_col = st.columns([1, 1], gap="large")

    with left_col:
        st.markdown(
            "<h3 style='color:#E8E8F0; font-weight:700; margin-bottom:1rem;'>🎯 Domain Scores</h3>",
            unsafe_allow_html=True,
        )
        _render_score_cards(scores)

    with right_col:
        st.markdown(
            "<h3 style='color:#E8E8F0; font-weight:700; margin-bottom:1rem;'>🕸️ Talent Radar</h3>",
            unsafe_allow_html=True,
        )
        fig = _build_radar(scores)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Score Table ───────────────────────────────────────────────────────────
    st.markdown(
        "<h3 style='color:#E8E8F0; font-weight:700; margin-bottom:1rem;'>📋 Detailed Score Breakdown</h3>",
        unsafe_allow_html=True,
    )

    df = pd.DataFrame(
        [
            {
                "Domain":    domain,
                "Score (%)": f"{score:.1f}",
                "Level":     get_score_level(score),
                "Icon":      get_domain_icon(domain),
            }
            for domain, score in sorted(scores.items(), key=lambda x: x[1], reverse=True)
        ]
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Icon":     st.column_config.TextColumn("", width="small"),
            "Domain":   st.column_config.TextColumn("Talent Domain", width="medium"),
            "Score (%)":st.column_config.TextColumn("Score", width="small"),
            "Level":    st.column_config.TextColumn("Level", width="small"),
        },
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Navigation CTAs ───────────────────────────────────────────────────────
    c_l, c_mid, c_r = st.columns(3)
    with c_l:
        if st.button("🤖  AI Analysis", use_container_width=True, key="dash_to_ai"):
            st.session_state.current_page = "AI Analysis"
            st.rerun()
    with c_mid:
        if st.button("🎯  Career Matches", use_container_width=True, key="dash_to_careers"):
            st.session_state.current_page = "Career Recommendations"
            st.rerun()
    with c_r:
        if st.button("🗺️  Learning Roadmap", use_container_width=True, key="dash_to_roadmap"):
            st.session_state.current_page = "Learning Roadmap"
            st.rerun()


# ── AI Analysis Panel ─────────────────────────────────────────────────────────
def show_ai_analysis() -> None:
    """Render the AI Analysis page (separate from Dashboard)."""
    if not _require_assessment():
        return

    scores = st.session_state.scores

    from core.career_mapping import get_best_career
    best_career, best_pct, _ = get_best_career(scores)

    # ── Header ───────────────────────────────────────────────────────────────
    st.markdown(
        """
        <h1 style="
            font-size:2.2rem; font-weight:800;
            background:linear-gradient(135deg,#6C63FF,#FF6584);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;
            background-clip:text; margin-bottom:0.2rem;
        ">🤖 AI-Powered Analysis</h1>
        <p style="color:#8888AA; margin:0 0 1.5rem; font-size:0.95rem;">
            Gemini AI analyses your talent profile to reveal hidden strengths and personalised insights.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # ── Profile Summary Card ──────────────────────────────────────────────────
    strongest = get_strongest_domain(scores)
    weakest   = get_weakest_domain(scores)

    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,rgba(108,99,255,0.15),rgba(67,230,197,0.08));
            border:1px solid rgba(108,99,255,0.35); border-radius:16px;
            padding:1.5rem 2rem; margin-bottom:1.5rem;
            display:flex; gap:2rem; flex-wrap:wrap;
        ">
            <div>
                <div style="color:#8888AA; font-size:0.75rem; font-weight:600; text-transform:uppercase;">Top Career Match</div>
                <div style="color:#43E6C5; font-weight:800; font-size:1.1rem;">{best_career}</div>
                <div style="color:#6C63FF; font-size:0.85rem;">{best_pct:.1f}% compatibility</div>
            </div>
            <div>
                <div style="color:#8888AA; font-size:0.75rem; font-weight:600; text-transform:uppercase;">Strongest Domain</div>
                <div style="color:#6C63FF; font-weight:800; font-size:1.1rem;">{strongest}</div>
                <div style="color:#8888AA; font-size:0.85rem;">{scores[strongest]:.1f}% score</div>
            </div>
            <div>
                <div style="color:#8888AA; font-size:0.75rem; font-weight:600; text-transform:uppercase;">Growth Area</div>
                <div style="color:#FF6584; font-weight:800; font-size:1.1rem;">{weakest}</div>
                <div style="color:#8888AA; font-size:0.85rem;">{scores[weakest]:.1f}% score</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Generate or Display Analysis ──────────────────────────────────────────
    cache_key = "ai_analysis_text"

    col_btn, col_clear = st.columns([3, 1])
    with col_btn:
        generate_btn = st.button(
            "✨  Generate AI Analysis",
            use_container_width=True,
            key="generate_ai",
            disabled=(cache_key in st.session_state),
        )
    with col_clear:
        if st.button("🔄 Regenerate", use_container_width=True, key="regen_ai"):
            if cache_key in st.session_state:
                del st.session_state[cache_key]
            st.rerun()

    if generate_btn or cache_key in st.session_state:
        if cache_key not in st.session_state:
            with st.spinner("🤖 Gemini AI is analysing your talent profile…"):
                from core.gemini_analysis import get_ai_analysis
                analysis = get_ai_analysis(scores, best_career)
                st.session_state[cache_key] = analysis

        analysis = st.session_state[cache_key]

        # ── Render in styled container ────────────────────────────────────────
        st.markdown(
            """
            <div style="
                background:linear-gradient(135deg,#1A1A2E,#16213E);
                border:1px solid rgba(108,99,255,0.25);
                border-radius:16px; padding:2rem;
                margin-top:1rem;
                box-shadow:0 8px 32px rgba(0,0,0,0.4);
            ">
            """,
            unsafe_allow_html=True,
        )
        st.markdown(analysis)
        st.markdown("</div>", unsafe_allow_html=True)

    else:
        # Placeholder CTA
        st.markdown(
            """
            <div style="
                text-align:center; padding:3rem;
                background:linear-gradient(135deg,rgba(108,99,255,0.08),rgba(67,230,197,0.05));
                border:1px dashed rgba(108,99,255,0.35); border-radius:16px;
            ">
                <div style="font-size:3rem; margin-bottom:1rem;">🤖</div>
                <h3 style="color:#6C63FF; font-weight:700;">Ready to Uncover Your Hidden Potential?</h3>
                <p style="color:#8888AA; margin:0; font-size:0.9rem;">
                    Click <strong>Generate AI Analysis</strong> above to receive personalised insights powered by Gemini.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
