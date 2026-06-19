"""
TalentLens AI – Career Recommendations Page
Displays top-5 career matches with match percentage, description, and required skills.
"""

import streamlit as st
import plotly.graph_objects as go
from typing import List, Tuple, Dict


def _require_assessment() -> bool:
    """Redirect to assessment if not yet completed."""
    if not st.session_state.get("assessment_complete"):
        st.markdown(
            """
            <div style="text-align:center; padding:4rem 2rem;
                        background:linear-gradient(135deg,rgba(108,99,255,0.1),rgba(255,101,132,0.05));
                        border:1px solid rgba(108,99,255,0.25); border-radius:20px;">
                <div style="font-size:4rem; margin-bottom:1rem;">🔒</div>
                <h2 style="color:#6C63FF; font-weight:700;">Assessment Required</h2>
                <p style="color:#8888AA; margin:0.5rem 0 1.5rem;">
                    Complete the talent assessment first to unlock personalised career recommendations.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("📝  Take Assessment", use_container_width=False, key="go_assess_rec"):
            st.session_state.current_page = "Assessment"
            st.rerun()
        return False
    return True


def _match_bar_chart(matches: List[Tuple[str, float, Dict]]) -> go.Figure:
    """Build a horizontal bar chart of career match percentages."""
    careers = [m[0] for m in reversed(matches)]
    pcts    = [m[1] for m in reversed(matches)]
    colors  = ["#6C63FF", "#43E6C5", "#FF6584", "#FFB347", "#A78BFA"]
    colors  = list(reversed(colors[: len(careers)]))

    fig = go.Figure(
        go.Bar(
            x=pcts,
            y=careers,
            orientation="h",
            marker=dict(
                color=colors,
                line=dict(width=0),
            ),
            text=[f"{p:.1f}%" for p in pcts],
            textposition="outside",
            textfont=dict(color="#E8E8F0", size=12),
            hovertemplate="<b>%{y}</b><br>Match: %{x:.1f}%<extra></extra>",
        )
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(26,26,46,0.6)",
        font=dict(color="#E8E8F0", family="Inter"),
        xaxis=dict(
            range=[0, 110],
            gridcolor="rgba(108,99,255,0.15)",
            zerolinecolor="rgba(108,99,255,0.2)",
            tickfont=dict(color="#8888AA", size=10),
        ),
        yaxis=dict(
            gridcolor="rgba(108,99,255,0.1)",
            tickfont=dict(color="#E8E8F0", size=12),
        ),
        height=320,
        margin=dict(l=10, r=60, t=20, b=20),
        bargap=0.35,
    )
    return fig


def show() -> None:
    """Render the Career Recommendations page."""
    if not _require_assessment():
        return

    scores = st.session_state.scores
    from core.career_mapping import get_top_careers

    matches = get_top_careers(scores, top_n=5)

    # Cache in session for PDF access
    st.session_state.career_matches = matches

    # ── Header ───────────────────────────────────────────────────────────────
    st.markdown(
        """
        <h1 style="
            font-size:2.2rem; font-weight:800;
            background:linear-gradient(135deg,#FF6584,#FFB347);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;
            background-clip:text; margin-bottom:0.2rem;
        ">🎯 Career Recommendations</h1>
        <p style="color:#8888AA; margin:0 0 1.5rem; font-size:0.95rem;">
            Your top 5 career matches ranked by compatibility with your talent profile.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # ── Best Match Banner ─────────────────────────────────────────────────────
    top_career, top_pct, top_info = matches[0]
    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,rgba(108,99,255,0.2),rgba(67,230,197,0.1));
            border:2px solid rgba(108,99,255,0.5); border-radius:18px;
            padding:1.5rem 2rem; margin-bottom:1.5rem;
            display:flex; align-items:center; gap:1.5rem; flex-wrap:wrap;
        ">
            <div style="font-size:3rem;">{top_info['icon']}</div>
            <div>
                <div style="color:#43E6C5; font-size:0.75rem; font-weight:700;
                            text-transform:uppercase; letter-spacing:0.1em;">🏆 Best Match</div>
                <div style="color:#E8E8F0; font-size:1.6rem; font-weight:800; margin:0.2rem 0;">
                    {top_career}
                </div>
                <div style="color:#6C63FF; font-size:1rem; font-weight:700;">
                    {top_pct:.1f}% Compatibility
                </div>
            </div>
            <div style="margin-left:auto; text-align:right;">
                <div style="color:#8888AA; font-size:0.8rem;">Avg. Salary</div>
                <div style="color:#FFB347; font-weight:700;">{top_info['avg_salary']}</div>
                <div style="color:#8888AA; font-size:0.75rem; margin-top:0.3rem;">Job Growth</div>
                <div style="color:#43E6C5; font-size:0.8rem; font-weight:600;">{top_info['growth']}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Match Bar Chart ───────────────────────────────────────────────────────
    st.markdown(
        "<h3 style='color:#E8E8F0; font-weight:700; margin-bottom:0.5rem;'>📊 Match Overview</h3>",
        unsafe_allow_html=True,
    )
    fig = _match_bar_chart(matches)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Career Detail Cards ───────────────────────────────────────────────────
    st.markdown(
        "<h3 style='color:#E8E8F0; font-weight:700; margin-bottom:1rem;'>📋 Detailed Career Profiles</h3>",
        unsafe_allow_html=True,
    )

    card_colors = ["#6C63FF", "#43E6C5", "#FF6584", "#FFB347", "#A78BFA"]

    for rank, (career, pct, info) in enumerate(matches, start=1):
        color = card_colors[(rank - 1) % len(card_colors)]

        with st.expander(
            f"{'🥇' if rank==1 else '🥈' if rank==2 else '🥉' if rank==3 else f'#{rank}'}  "
            f"{info['icon']} {career}  ·  {pct:.1f}% match",
            expanded=(rank == 1),
        ):
            left, right = st.columns([3, 2], gap="large")

            with left:
                # ── Description ───────────────────────────────────────────────
                st.markdown(
                    f"""
                    <div style="
                        height:3px;
                        background:linear-gradient(90deg,{color},transparent);
                        border-radius:2px; margin-bottom:1rem;
                    "></div>
                    <p style="color:#C0C0D8; font-size:0.93rem; line-height:1.7; margin-bottom:1rem;">
                        {info['description']}
                    </p>
                    """,
                    unsafe_allow_html=True,
                )

                # ── Required Skills ───────────────────────────────────────────
                st.markdown(
                    f"<div style='color:{color}; font-weight:700; font-size:0.85rem; "
                    f"text-transform:uppercase; margin-bottom:0.6rem;'>Required Skills</div>",
                    unsafe_allow_html=True,
                )
                skill_html = " ".join(
                    f"""<span style="
                        display:inline-block; padding:0.3rem 0.75rem;
                        background:{color}18; border:1px solid {color}44;
                        border-radius:999px; color:{color};
                        font-size:0.78rem; font-weight:600; margin:0.2rem;
                    ">{skill}</span>"""
                    for skill in info["required_skills"]
                )
                st.markdown(skill_html, unsafe_allow_html=True)

            with right:
                # ── Match Gauge ────────────────────────────────────────────────
                gauge = go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=pct,
                        number=dict(
                            suffix="%",
                            font=dict(size=28, color=color, family="Inter"),
                        ),
                        gauge=dict(
                            axis=dict(range=[0, 100], tickwidth=1, tickcolor="#8888AA"),
                            bar=dict(color=color, thickness=0.25),
                            bgcolor="rgba(26,26,46,0.8)",
                            borderwidth=0,
                            steps=[
                                dict(range=[0, 40],  color="rgba(255,255,255,0.04)"),
                                dict(range=[40, 70], color="rgba(255,255,255,0.07)"),
                                dict(range=[70, 100],color="rgba(255,255,255,0.10)"),
                            ],
                            threshold=dict(
                                line=dict(color="#43E6C5", width=3),
                                thickness=0.8,
                                value=pct,
                            ),
                        ),
                        title=dict(
                            text="Match Score",
                            font=dict(size=12, color="#8888AA"),
                        ),
                    )
                )
                gauge.update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    height=220,
                    margin=dict(l=20, r=20, t=30, b=10),
                    font=dict(color="#E8E8F0", family="Inter"),
                )
                st.plotly_chart(gauge, use_container_width=True, config={"displayModeBar": False})

                # ── Salary & Growth ────────────────────────────────────────────
                st.markdown(
                    f"""
                    <div style="
                        background:rgba(255,255,255,0.04); border-radius:10px;
                        padding:0.9rem 1rem; text-align:center; margin-top:-0.5rem;
                    ">
                        <div style="color:#8888AA; font-size:0.72rem; text-transform:uppercase;">Avg. Salary</div>
                        <div style="color:#FFB347; font-weight:700; font-size:0.9rem;">{info['avg_salary']}</div>
                        <div style="color:#8888AA; font-size:0.72rem; text-transform:uppercase; margin-top:0.5rem;">Job Growth</div>
                        <div style="color:#43E6C5; font-size:0.82rem; font-weight:600;">{info['growth']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Navigation ────────────────────────────────────────────────────────────
    col_l, col_r = st.columns(2)
    with col_l:
        if st.button("🗺️  Generate My Roadmap", use_container_width=True, key="rec_to_roadmap"):
            st.session_state.current_page = "Learning Roadmap"
            st.rerun()
    with col_r:
        if st.button("📄  Download PDF Report", use_container_width=True, key="rec_to_pdf"):
            st.session_state.current_page = "PDF Report"
            st.rerun()
