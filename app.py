"""
TalentLens AI - Main Application Entry Point
Discover Your Hidden Potential

This is the main Streamlit application file that sets up the page configuration,
sidebar navigation, and routes users to different pages of the application.
"""

import streamlit as st
from pathlib import Path

# Load .env file (GEMINI_API_KEY etc.)
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).parent / ".env")
except ImportError:
    pass  # python-dotenv not installed; rely on system env vars

# ─── Page Configuration ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="TalentLens AI – Discover Your Hidden Potential",
    page_icon="🔭",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://github.com/talentlens-ai",
        "About": "TalentLens AI – Hackathon MVP by Team Innovators",
    },
)

# ─── Global CSS ──────────────────────────────────────────────────────────────
def load_global_css() -> None:
    """Inject global CSS styles into the Streamlit app."""
    st.markdown(
        """
        <style>
        /* ── Google Font ── */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

        /* ── Root Variables ── */
        :root {
            --primary:       #6C63FF;
            --primary-dark:  #4A42D0;
            --secondary:     #FF6584;
            --accent:        #43E6C5;
            --bg-dark:       #0F0F1A;
            --bg-card:       #1A1A2E;
            --bg-card2:      #16213E;
            --text-primary:  #E8E8F0;
            --text-muted:    #8888AA;
            --border:        rgba(108, 99, 255, 0.25);
            --glass:         rgba(255, 255, 255, 0.05);
            --shadow:        0 8px 32px rgba(0, 0, 0, 0.4);
        }

        /* ── Base ── */
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-dark);
            color: var(--text-primary);
        }

        /* ── Hide Streamlit Branding ── */
        #MainMenu, footer, header { visibility: hidden; }
        .stDeployButton { display: none; }

        /* ── Main Container ── */
        .main .block-container {
            padding: 2rem 3rem;
            max-width: 1200px;
        }

        /* ── Sidebar ── */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #1A1A2E 0%, #16213E 100%);
            border-right: 1px solid var(--border);
        }
        [data-testid="stSidebar"] .stMarkdown p {
            color: var(--text-muted);
            font-size: 0.8rem;
        }

        /* ── Buttons ── */
        .stButton > button {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 0.6rem 1.8rem;
            font-weight: 600;
            font-size: 0.95rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(108, 99, 255, 0.35);
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(108, 99, 255, 0.55);
        }

        /* ── Radio Buttons ── */
        .stRadio > label { color: var(--text-primary); font-weight: 500; }
        .stRadio [data-testid="stMarkdownContainer"] p { color: var(--text-muted); }

        /* ── Progress Bar ── */
        .stProgress > div > div {
            background: linear-gradient(90deg, var(--primary), var(--accent));
            border-radius: 10px;
        }

        /* ── Expander ── */
        .streamlit-expanderHeader {
            background: var(--bg-card);
            border-radius: 8px;
            border: 1px solid var(--border);
        }

        /* ── Divider ── */
        hr { border-color: var(--border); }

        /* ── Metric ── */
        [data-testid="stMetricValue"] { color: var(--primary); font-weight: 700; }

        /* ── Scrollbar ── */
        ::-webkit-scrollbar { width: 6px; }
        ::-webkit-scrollbar-track { background: var(--bg-dark); }
        ::-webkit-scrollbar-thumb { background: var(--primary); border-radius: 3px; }

        /* ── Custom Cards ── */
        .talent-card {
            background: linear-gradient(135deg, var(--bg-card) 0%, var(--bg-card2) 100%);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 1.5rem;
            margin: 0.5rem 0;
            transition: all 0.3s ease;
            box-shadow: var(--shadow);
        }
        .talent-card:hover {
            border-color: var(--primary);
            transform: translateY(-3px);
            box-shadow: 0 12px 40px rgba(108, 99, 255, 0.3);
        }

        /* ── Gradient Text ── */
        .gradient-text {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        /* ── Section Header ── */
        .section-header {
            font-size: 1.8rem;
            font-weight: 800;
            margin-bottom: 1.5rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid var(--border);
        }

        /* ── Badge ── */
        .badge {
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
        }
        .badge-primary { background: rgba(108,99,255,0.2); color: var(--primary); border: 1px solid var(--primary); }
        .badge-accent  { background: rgba(67,230,197,0.2); color: var(--accent);   border: 1px solid var(--accent); }
        .badge-danger  { background: rgba(255,101,132,0.2); color: var(--secondary); border: 1px solid var(--secondary); }
        </style>
        """,
        unsafe_allow_html=True,
    )


def sidebar_navigation() -> str:
    """
    Render the sidebar navigation and return the selected page name.

    Returns:
        str: The name of the currently selected page.
    """
    with st.sidebar:
        # ── Logo / Brand ──
        st.markdown(
            """
            <div style="text-align:center; padding: 1.5rem 0 1rem;">
                <div style="font-size:2.8rem; margin-bottom:0.3rem;">🔭</div>
                <h2 style="color:#6C63FF; font-weight:800; margin:0; font-size:1.3rem;">TalentLens AI</h2>
                <p style="color:#8888AA; font-size:0.75rem; margin:0.25rem 0 0;">Discover Your Hidden Potential</p>
            </div>
            <hr style="border-color:rgba(108,99,255,0.25); margin:0.5rem 0 1rem;">
            """,
            unsafe_allow_html=True,
        )

        # ── Navigation ──
        pages = {
            "🏠  Home":                 "Home",
            "📝  Assessment":           "Assessment",
            "📊  Dashboard":            "Dashboard",
            "🤖  AI Analysis":          "AI Analysis",
            "🎯  Career Recommendations": "Career Recommendations",
            "🗺️  Learning Roadmap":     "Learning Roadmap",
            "📄  PDF Report":           "PDF Report",
        }

        # Track current page in session_state
        if "current_page" not in st.session_state:
            st.session_state.current_page = "Home"

        selected = None
        for label, page in pages.items():
            is_active = st.session_state.current_page == page
            btn_style = (
                "background:linear-gradient(135deg,#6C63FF,#4A42D0); color:white;"
                if is_active
                else "background:transparent; color:#8888AA;"
            )
            if st.sidebar.button(
                label,
                key=f"nav_{page}",
                use_container_width=True,
            ):
                selected = page

        if selected:
            st.session_state.current_page = selected
            st.rerun()

        # ── Assessment Progress Indicator ──
        st.markdown("<hr style='border-color:rgba(108,99,255,0.25);'>", unsafe_allow_html=True)
        if st.session_state.get("assessment_complete"):
            st.markdown(
                """
                <div style="text-align:center; padding:0.5rem;">
                    <span style="color:#43E6C5; font-size:0.85rem; font-weight:600;">✅ Assessment Complete</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
                <div style="text-align:center; padding:0.5rem;">
                    <span style="color:#FF6584; font-size:0.8rem;">⚡ Take Assessment First</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # ── Footer ──
        st.markdown(
            """
            <div style="position:absolute; bottom:1rem; left:0; right:0; text-align:center;">
                <p style="color:#444466; font-size:0.7rem;">Built with ❤️ for Hackathon 2026</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    return st.session_state.get("current_page", "Home")


def main() -> None:
    """Main application entry point – loads CSS, renders sidebar, routes pages."""
    load_global_css()
    page = sidebar_navigation()

    # ── Dynamic Page Routing ──
    if page == "Home":
        from pages.home import show
        show()
    elif page == "Assessment":
        from pages.assessment import show
        show()
    elif page == "Dashboard":
        from pages.dashboard import show
        show()
    elif page == "AI Analysis":
        from pages.dashboard import show_ai_analysis
        show_ai_analysis()
    elif page == "Career Recommendations":
        from pages.recommendations import show
        show()
    elif page == "Learning Roadmap":
        from pages.roadmap import show
        show()
    elif page == "PDF Report":
        from pages.report import show
        show()


if __name__ == "__main__":
    main()
