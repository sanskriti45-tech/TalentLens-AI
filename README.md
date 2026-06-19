# TalentLens AI – Discover Your Hidden Potential

<div align="center">

![TalentLens AI](https://img.shields.io/badge/TalentLens-AI-6C63FF?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Gemini-AI-4285F4?style=for-the-badge&logo=google&logoColor=white)

**A full-stack AI-powered talent assessment and career guidance platform built for hackathons.**

[🚀 Live Demo](#) · [📝 Report Bug](#) · [✨ Request Feature](#)

</div>

---

## 🔭 About

**TalentLens AI** helps students and young professionals identify hidden talents and receive personalised career recommendations and learning roadmaps — powered by **Google Gemini AI**.

### ✨ Features

| Feature | Description |
|---|---|
| 📝 **30-Question Assessment** | Covers 6 talent domains: Analytical Thinking, Creativity, Communication, Leadership, Problem Solving, Technical Aptitude |
| 📊 **Interactive Dashboard** | Radar chart, score cards, and detailed breakdowns using Plotly |
| 🤖 **Gemini AI Analysis** | Hidden strengths, personality traits, improvement areas, and motivational insights |
| 🎯 **Career Recommendations** | Top 5 career matches with compatibility scores, skill maps, salary ranges |
| 🗺️ **4-Month Roadmap** | Personalised learning plan with courses, projects, and milestones |
| 📄 **PDF Report** | Downloadable 5-page branded PDF report using FPDF |

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python 3.10+
- **AI Engine:** Google Gemini 1.5 Flash
- **Visualisation:** Plotly, Pandas
- **PDF Generation:** FPDF2
- **Deployment:** Streamlit Cloud

---

## 📁 Project Structure

```
TalentLensAI/
├── app.py                    # Main entry point, routing, global CSS
├── pages/
│   ├── home.py               # Landing page
│   ├── assessment.py         # 30-question assessment
│   ├── dashboard.py          # Dashboard + AI Analysis panel
│   ├── recommendations.py    # Career recommendations
│   ├── roadmap.py            # 4-month learning roadmap
│   └── report.py             # PDF report generator
├── core/
│   ├── scoring.py            # Likert → percentage scoring engine
│   ├── career_mapping.py     # Weighted career compatibility matching
│   ├── gemini_analysis.py    # Gemini API integration + fallback
│   └── roadmap_generator.py  # 4-month roadmap templates
├── assets/                   # Static assets (images, icons)
├── .streamlit/
│   └── config.toml           # Streamlit dark theme config
├── .env                      # API keys (not committed)
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey) (free tier available)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/TalentLensAI.git
cd TalentLensAI

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your Gemini API key
# Edit .env and replace the placeholder:
echo "GEMINI_API_KEY=your_actual_key_here" > .env

# 5. Run the app
streamlit run app.py
```

The app will open at **http://localhost:8501**

---

## 🔑 API Key Setup

TalentLens AI uses the **Google Gemini 1.5 Flash** model for AI analysis.

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create a free API key
3. Add it to your `.env` file:
   ```
   GEMINI_API_KEY=AIza...your_key_here
   ```

> **Note:** The app works fully without an API key — it uses a rule-based fallback analysis when Gemini is unavailable.

---

## ☁️ Deploy to Streamlit Cloud

1. Push your code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Set `app.py` as the main file
5. Add `GEMINI_API_KEY` in **Secrets** settings
6. Deploy! 🚀

---

## 📊 How It Works

```
User completes 30 questions
         │
         ▼
Scoring Engine (scoring.py)
  • Maps Strongly Agree→5 ... Strongly Disagree→1
  • Calculates % per domain
         │
         ▼
Career Mapping (career_mapping.py)
  • Weighted dot-product against 6 career profiles
  • Returns top-5 ranked careers
         │
         ├──────────────────────────┐
         ▼                          ▼
Gemini AI Analysis           Roadmap Generator
(gemini_analysis.py)    (roadmap_generator.py)
  • Hidden strengths           • 4-month plan
  • Personality traits         • Skills, courses
  • Growth advice              • Projects & milestones
         │                          │
         └──────────────────────────┘
                    │
                    ▼
             PDF Report (report.py)
          • 5-page branded PDF
          • Download via browser
```

---

## 🎨 Design Philosophy

- **Dark mode first** with a purple/teal/coral palette (`#6C63FF`, `#43E6C5`, `#FF6584`)
- **Glassmorphism cards** with subtle glows and hover effects
- **Plotly** for interactive, animated charts (radar + gauge + bar)
- **Inter font** via Google Fonts for a clean, modern feel
- **Micro-animations** and transitions for a premium feel

---

## 🧠 Talent Domains

| Domain | Description |
|---|---|
| 🧠 Analytical Thinking | Logic, patterns, data-driven decisions |
| 🎨 Creativity | Originality, imagination, artistic expression |
| 💬 Communication | Clarity, listening, public speaking |
| 👑 Leadership | Vision, motivation, decision-making |
| 🔧 Problem Solving | Persistence, root-cause analysis, resilience |
| 💻 Technical Aptitude | Technology affinity, learning new tools |

---

## 📄 License

MIT License – feel free to use this for your own hackathon projects!

---

## 🙏 Acknowledgements

- [Google Gemini AI](https://deepmind.google/technologies/gemini/) for the AI engine
- [Streamlit](https://streamlit.io/) for the rapid web framework
- [Plotly](https://plotly.com/) for beautiful interactive charts
- [FPDF2](https://py-fpdf2.readthedocs.io/) for PDF generation

---

<div align="center">
  Built with ❤️ for Hackathon 2026 · <strong>Team Innovators</strong>
</div>
