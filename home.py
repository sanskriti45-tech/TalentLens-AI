"""
TalentLens AI – Home Page
Renders the landing page with hero section, feature highlights,
stats banner, and a call-to-action button.
"""

import streamlit as st


def show() -> None:
    """Render the Home / Landing page."""

    # ── Hero Section ──────────────────────────────────────────────────────────
    st.markdown(
        """
        <div style="text-align:center; padding: 3rem 1rem 2rem;">
            <div style="font-size:4rem; margin-bottom:0.5rem; animation: pulse 2s infinite;">🔭</div>
            <h1 style="
                font-size: clamp(2rem, 5vw, 3.5rem);
                font-weight: 900;
                background: linear-gradient(135deg, #6C63FF 0%, #43E6C5 60%, #FF6584 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                margin: 0;
                line-height: 1.15;
            ">TalentLens AI</h1>
            <h2 style="
                font-size: clamp(1.1rem, 3vw, 1.6rem);
                font-weight: 500;
                color: #8888AA;
                margin: 0.5rem 0 1rem;
            ">Discover Your Hidden Potential</h2>
            <p style="
                max-width: 650px;
                margin: 0 auto 2rem;
                color: #A0A0C0;
                font-size: 1.05rem;
                line-height: 1.7;
            ">
                TalentLens AI helps <strong style="color:#6C63FF;">students</strong> and
                <strong style="color:#43E6C5;">young professionals</strong> identify hidden talents
                and receive personalised career recommendations and learning roadmaps — powered by
                <strong style="color:#FF6584;">Gemini AI</strong>.
            </p>
        </div>

        <style>
        @keyframes pulse {
            0%,100% { transform: scale(1); }
            50%      { transform: scale(1.1); }
        }
        @keyframes fadeInUp {
            from { opacity:0; transform:translateY(30px); }
            to   { opacity:1; transform:translateY(0);    }
        }
        .feature-card {
            animation: fadeInUp 0.6s ease forwards;
            background: linear-gradient(135deg, #1A1A2E 0%, #16213E 100%);
            border: 1px solid rgba(108,99,255,0.25);
            border-radius: 18px;
            padding: 2rem 1.5rem;
            text-align: center;
            transition: all 0.3s ease;
            height: 100%;
            box-shadow: 0 8px 32px rgba(0,0,0,0.4);
        }
        .feature-card:hover {
            border-color: #6C63FF;
            transform: translateY(-6px);
            box-shadow: 0 16px 48px rgba(108,99,255,0.3);
        }
        .stat-box {
            background: linear-gradient(135deg, rgba(108,99,255,0.15) 0%, rgba(67,230,197,0.1) 100%);
            border: 1px solid rgba(108,99,255,0.3);
            border-radius: 14px;
            padding: 1.5rem;
            text-align: center;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # ── CTA Button ────────────────────────────────────────────────────────────
    col_l, col_c, col_r = st.columns([1, 2, 1])
    with col_c:
        if st.button("🚀  Start Your Assessment Now", use_container_width=True, key="hero_cta"):
            st.session_state.current_page = "Assessment"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Stats Banner ─────────────────────────────────────────────────────────
    s1, s2, s3, s4 = st.columns(4)
    stats = [
        ("30", "Questions"),
        ("6", "Talent Domains"),
        ("5+", "Career Paths"),
        ("4-Month", "Roadmap"),
    ]
    for col, (val, label) in zip([s1, s2, s3, s4], stats):
        with col:
            st.markdown(
                f"""
                <div class="stat-box">
                    <div style="font-size:2rem; font-weight:800; color:#6C63FF;">{val}</div>
                    <div style="color:#8888AA; font-size:0.85rem; margin-top:0.3rem;">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br><br>", unsafe_allow_html=True)

    # ── Feature Cards ─────────────────────────────────────────────────────────
    st.markdown(
        """
        <h3 style="text-align:center; font-size:1.6rem; font-weight:700; color:#E8E8F0; margin-bottom:1.5rem;">
            Everything You Need to <span style="color:#6C63FF;">Unlock Your Potential</span>
        </h3>
        """,
        unsafe_allow_html=True,
    )

    features = [
        {
            "icon": "📝",
            "title": "Talent Assessment",
            "desc": "Answer 30 carefully crafted questions across 6 domains to create your unique talent profile.",
            "color": "#6C63FF",
            "delay": "0.1s",
        },
        {
            "icon": "🤖",
            "title": "AI Analysis",
            "desc": "Gemini AI uncovers your hidden strengths, personality traits and personalised growth advice.",
            "color": "#43E6C5",
            "delay": "0.2s",
        },
        {
            "icon": "🎯",
            "title": "Career Recommendations",
            "desc": "Receive top-5 career matches with compatibility scores, skill requirements and descriptions.",
            "color": "#FF6584",
            "delay": "0.3s",
        },
        {
            "icon": "🗺️",
            "title": "Learning Roadmap",
            "desc": "Get a structured 4-month learning plan with courses, projects and milestones tailored to you.",
            "color": "#FFB347",
            "delay": "0.4s",
        },
    ]

    cols = st.columns(4)
    for col, feat in zip(cols, features):
        with col:
            st.markdown(
                f"""
                <div class="feature-card" style="animation-delay:{feat['delay']};">
                    <div style="font-size:2.5rem; margin-bottom:1rem;">{feat['icon']}</div>
                    <h4 style="color:{feat['color']}; font-weight:700; margin:0 0 0.75rem; font-size:1.05rem;">
                        {feat['title']}
                    </h4>
                    <p style="color:#A0A0C0; font-size:0.88rem; line-height:1.6; margin:0;">
                        {feat['desc']}
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br><br>", unsafe_allow_html=True)

    # ── How It Works ─────────────────────────────────────────────────────────
    st.markdown(
        """
        <h3 style="text-align:center; font-size:1.6rem; font-weight:700; color:#E8E8F0; margin-bottom:2rem;">
            How It <span style="color:#43E6C5;">Works</span>
        </h3>
        """,
        unsafe_allow_html=True,
    )

    steps = [
        ("1", "#6C63FF", "Take the Assessment", "Complete 30 questions that reveal your natural talents across 6 dimensions."),
        ("2", "#43E6C5", "Get AI Insights",     "Our Gemini-powered engine analyses your profile and generates deep insights."),
        ("3", "#FF6584", "Explore Careers",      "Browse personalised career matches with detailed descriptions and skill maps."),
        ("4", "#FFB347", "Follow Your Roadmap",  "Download your 4-month learning plan and start building your future today."),
    ]

    c1, c2, c3, c4 = st.columns(4)
    for col, (num, color, title, desc) in zip([c1, c2, c3, c4], steps):
        with col:
            st.markdown(
                f"""
                <div style="text-align:center; padding:1rem;">
                    <div style="
                        width:52px; height:52px; border-radius:50%;
                        background:linear-gradient(135deg,{color}55,{color}22);
                        border:2px solid {color};
                        display:flex; align-items:center; justify-content:center;
                        font-size:1.3rem; font-weight:800; color:{color};
                        margin:0 auto 1rem;
                    ">{num}</div>
                    <h5 style="color:#E8E8F0; font-weight:700; margin:0 0 0.5rem; font-size:0.95rem;">{title}</h5>
                    <p style="color:#8888AA; font-size:0.82rem; line-height:1.55; margin:0;">{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Talent Domains Preview ────────────────────────────────────────────────
    st.markdown(
        """
        <h3 style="text-align:center; font-size:1.6rem; font-weight:700; color:#E8E8F0; margin-bottom:1.5rem;">
            Talent <span style="color:#6C63FF;">Domains</span> We Assess
        </h3>
        """,
        unsafe_allow_html=True,
    )

    domains = [
        ("🧠", "Analytical Thinking", "#6C63FF"),
        ("🎨", "Creativity",          "#FF6584"),
        ("💬", "Communication",       "#43E6C5"),
        ("👑", "Leadership",          "#FFB347"),
        ("🔧", "Problem Solving",     "#A78BFA"),
        ("💻", "Technical Aptitude",  "#34D399"),
    ]

    d_cols = st.columns(6)
    for col, (icon, name, color) in zip(d_cols, domains):
        with col:
            st.markdown(
                f"""
                <div style="
                    text-align:center; padding:1.2rem 0.5rem;
                    background:linear-gradient(135deg,{color}18,{color}08);
                    border:1px solid {color}44;
                    border-radius:14px;
                    transition:all 0.3s;
                ">
                    <div style="font-size:2rem;">{icon}</div>
                    <div style="color:{color}; font-size:0.75rem; font-weight:600; margin-top:0.5rem;">{name}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br><br>", unsafe_allow_html=True)

    # ── Final CTA ─────────────────────────────────────────────────────────────
    st.markdown(
        """
        <div style="
            background:linear-gradient(135deg,rgba(108,99,255,0.2),rgba(67,230,197,0.1));
            border:1px solid rgba(108,99,255,0.35);
            border-radius:20px;
            padding:2.5rem;
            text-align:center;
        ">
            <h3 style="color:#E8E8F0; font-weight:700; font-size:1.5rem; margin:0 0 0.75rem;">
                Ready to Discover What You're Truly Capable Of?
            </h3>
            <p style="color:#A0A0C0; margin:0 0 1.5rem; font-size:0.95rem;">
                It takes less than 10 minutes. No sign-up required.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col_l2, col_c2, col_r2 = st.columns([1, 2, 1])
    with col_c2:
        if st.button("✨  Begin Assessment", use_container_width=True, key="bottom_cta"):
            st.session_state.current_page = "Assessment"
            st.rerun()
