"""
TalentLens AI – Roadmap Generator
Produces a structured 4-month learning roadmap based on the best-matching career.
"""

from typing import Dict, List, Any


# ── Roadmap Templates ─────────────────────────────────────────────────────────
ROADMAPS: Dict[str, List[Dict[str, Any]]] = {

    "Software Engineer": [
        {
            "month": 1, "theme": "Foundations",
            "icon": "🏗️", "color": "#6C63FF",
            "skills":   ["Python basics", "HTML/CSS", "Git & GitHub", "Terminal / CLI"],
            "courses":  ["CS50 (Harvard/edX)", "Python for Everybody (Coursera)", "The Odin Project"],
            "projects": ["Build a CLI to-do list app", "Personal portfolio website"],
            "milestone": "Write 500+ lines of code and push to GitHub",
        },
        {
            "month": 2, "theme": "Intermediate Skills",
            "icon": "⚙️", "color": "#43E6C5",
            "skills":   ["Data Structures & Algorithms", "REST APIs", "Databases (SQL)", "OOP principles"],
            "courses":  ["Grokking Algorithms (book)", "FastAPI / Flask Tutorial", "SQL for Data Science"],
            "projects": ["CRUD web app with a database", "Weather dashboard using a public API"],
            "milestone": "Deploy a live web app on Render or Railway",
        },
        {
            "month": 3, "theme": "Projects & Portfolio",
            "icon": "🚀", "color": "#FF6584",
            "skills":   ["System design basics", "Testing (pytest)", "Docker intro", "CI/CD pipelines"],
            "courses":  ["System Design Primer (GitHub)", "Docker for Beginners", "GitHub Actions tutorial"],
            "projects": ["Full-stack project (backend + frontend)", "Contribute to 1 open-source repo"],
            "milestone": "Launch project on Product Hunt or GitHub with 10+ stars",
        },
        {
            "month": 4, "theme": "Advanced Topics",
            "icon": "🏆", "color": "#FFB347",
            "skills":   ["Cloud (AWS/GCP basics)", "Microservices", "Interview prep", "LeetCode (DSA)"],
            "courses":  ["AWS Cloud Practitioner", "Designing Data-Intensive Applications (book)", "NeetCode 150"],
            "projects": ["Scalable SaaS micro-project", "Mock interview practice (Pramp / interviewing.io)"],
            "milestone": "Apply to 10 positions or land a freelance contract",
        },
    ],

    "Data Scientist": [
        {
            "month": 1, "theme": "Foundations",
            "icon": "🏗️", "color": "#6C63FF",
            "skills":   ["Python (NumPy, Pandas)", "Statistics basics", "Data cleaning", "Jupyter Notebooks"],
            "courses":  ["Python for Data Science (IBM/Coursera)", "Khan Academy Statistics", "Kaggle Learn"],
            "projects": ["EDA on a public dataset (Titanic)", "Data cleaning challenge"],
            "milestone": "Complete 3 Kaggle notebooks and publish findings",
        },
        {
            "month": 2, "theme": "Machine Learning Core",
            "icon": "⚙️", "color": "#43E6C5",
            "skills":   ["Scikit-learn", "Supervised / Unsupervised learning", "Feature engineering", "Model evaluation"],
            "courses":  ["Machine Learning Specialization (Andrew Ng)", "Hands-On ML with Scikit-Learn (book)"],
            "projects": ["House price prediction model", "Customer churn classifier"],
            "milestone": "Score top 30% on a Kaggle competition",
        },
        {
            "month": 3, "theme": "Deep Learning & Visualisation",
            "icon": "🚀", "color": "#FF6584",
            "skills":   ["TensorFlow / PyTorch basics", "Neural networks", "Plotly & Tableau", "SQL advanced"],
            "courses":  ["Deep Learning Specialization (Coursera)", "Plotly Dash tutorial", "Mode Analytics SQL"],
            "projects": ["Image classifier (CNN)", "Interactive dashboard with Plotly Dash"],
            "milestone": "Publish a Medium article on your ML project",
        },
        {
            "month": 4, "theme": "Production & Career",
            "icon": "🏆", "color": "#FFB347",
            "skills":   ["MLOps basics", "BigQuery / Spark", "Model deployment (FastAPI)", "Interview prep"],
            "courses":  ["MLOps Specialization (DeepLearning.AI)", "Google BigQuery tutorial", "LeetCode SQL 50"],
            "projects": ["End-to-end ML pipeline with MLflow", "Deploy model as REST API"],
            "milestone": "Build a public portfolio with 3 complete DS projects",
        },
    ],

    "Product Manager": [
        {
            "month": 1, "theme": "PM Fundamentals",
            "icon": "🏗️", "color": "#6C63FF",
            "skills":   ["Product thinking", "User research methods", "Writing PRDs", "Agile / Scrum"],
            "courses":  ["Product Management (Udemy – Cole Mercer)", "Shape Up (Basecamp, free)", "Lenny's Newsletter"],
            "projects": ["Tear-down analysis of 3 popular apps", "Write a PRD for a feature you wish existed"],
            "milestone": "Complete a product case study end-to-end",
        },
        {
            "month": 2, "theme": "Data & Strategy",
            "icon": "⚙️", "color": "#43E6C5",
            "skills":   ["SQL for PMs", "A/B testing basics", "Metrics & OKRs", "Competitive analysis"],
            "courses":  ["SQL for Non-Programmers (Mode)", "Reforge Growth Series", "Product Strategy (SVPG)"],
            "projects": ["Define OKRs for an existing product", "Run a mock A/B test analysis"],
            "milestone": "Present a product strategy deck to peers for feedback",
        },
        {
            "month": 3, "theme": "Execution & Prototyping",
            "icon": "🚀", "color": "#FF6584",
            "skills":   ["Figma (basic wireframing)", "Sprint planning", "Stakeholder management", "Roadmapping"],
            "courses":  ["Figma for PMs (YouTube)", "Scrum Master Certification (free resources)", "PM Exercises"],
            "projects": ["Build a clickable prototype for an app idea", "Run a 2-week sprint simulation"],
            "milestone": "Ship a side-project feature from idea to prototype",
        },
        {
            "month": 4, "theme": "Career Acceleration",
            "icon": "🏆", "color": "#FFB347",
            "skills":   ["PM interviews (case + behavioural)", "Networking", "Portfolio building", "Public speaking"],
            "courses":  ["Cracking the PM Interview (book)", "Product Alliance PM Bootcamp", "Toastmasters"],
            "projects": ["Build a PM portfolio site", "Do 10 mock PM interviews"],
            "milestone": "Apply to 15 APM / PM roles or land a PM internship",
        },
    ],

    "UI/UX Designer": [
        {
            "month": 1, "theme": "Design Foundations",
            "icon": "🏗️", "color": "#6C63FF",
            "skills":   ["Design principles (Gestalt, colour theory)", "Typography", "Figma basics", "Accessibility (a11y)"],
            "courses":  ["Google UX Design Certificate (Coursera)", "Figma Crash Course (YouTube)", "Refactoring UI (book)"],
            "projects": ["Redesign a bad mobile app screen", "Create a 3-page portfolio concept"],
            "milestone": "Publish first Figma design to Behance or Dribbble",
        },
        {
            "month": 2, "theme": "UX Research & Wireframing",
            "icon": "⚙️", "color": "#43E6C5",
            "skills":   ["User interviews", "Journey mapping", "Lo-fi wireframes", "Information architecture"],
            "courses":  ["Nielsen Norman Group articles", "UX Research (Interaction Design Foundation)", "Just Enough Research (book)"],
            "projects": ["Full UX research report for a real problem", "Low-fidelity prototype tested with 3 users"],
            "milestone": "Complete a UX case study with research → solution",
        },
        {
            "month": 3, "theme": "Hi-Fi Design & Prototyping",
            "icon": "🚀", "color": "#FF6584",
            "skills":   ["Design systems", "Auto-layout in Figma", "Micro-animations", "Usability testing"],
            "courses":  ["Advanced Figma (DesignCourse YouTube)", "Motion Design (School of Motion)", "Material Design docs"],
            "projects": ["Design a full mobile app (10+ screens)", "Conduct usability testing sessions"],
            "milestone": "Present design to 5 strangers and iterate based on feedback",
        },
        {
            "month": 4, "theme": "Portfolio & Career",
            "icon": "🏆", "color": "#FFB347",
            "skills":   ["Portfolio presentation", "Design critiques", "Front-end basics (HTML/CSS)", "Client communication"],
            "courses":  ["Figma to Code basics", "Portfolio Reviews (ADPList mentors)", "The Design Portfolio Handbook"],
            "projects": ["3 complete case studies in portfolio", "Cold-email 10 designers for feedback"],
            "milestone": "Land a freelance gig or junior design role",
        },
    ],

    "Teacher / Educator": [
        {
            "month": 1, "theme": "Pedagogy Foundations",
            "icon": "🏗️", "color": "#6C63FF",
            "skills":   ["Learning theories (Bloom's Taxonomy)", "Lesson planning", "Classroom management", "Public speaking"],
            "courses":  ["Education for All (Coursera)", "Toastmasters (public speaking)", "The Courage to Teach (book)"],
            "projects": ["Create a 5-lesson curriculum on a topic you love", "Record a 5-minute mini-lecture"],
            "milestone": "Teach a topic to 5 real people and collect feedback",
        },
        {
            "month": 2, "theme": "Ed-Tech & Content Creation",
            "icon": "⚙️", "color": "#43E6C5",
            "skills":   ["Canva / Google Slides", "Loom / video recording", "Kahoot & interactive tools", "Learning Management Systems"],
            "courses":  ["Instructional Design (ATD)", "Creating Online Courses (Thinkific/Teachable tutorials)"],
            "projects": ["Create a full Kahoot lesson", "Upload first video lesson to YouTube"],
            "milestone": "Launch a free mini-course online (Notion or Teachable)",
        },
        {
            "month": 3, "theme": "Advanced Teaching & Mentoring",
            "icon": "🚀", "color": "#FF6584",
            "skills":   ["Differentiated instruction", "Assessment design", "1-on-1 coaching", "Feedback techniques"],
            "courses":  ["Coaching Skills for Managers (Coursera)", "Visible Learning (Hattie, book)", "CELTA intro resources"],
            "projects": ["Mentor 2 students through a 4-week programme", "Build a complete assessment framework"],
            "milestone": "Collect 10 testimonials from students you've helped",
        },
        {
            "month": 4, "theme": "Career & Impact",
            "icon": "🏆", "color": "#FFB347",
            "skills":   ["Grant writing basics", "Community building", "LinkedIn thought leadership", "TEDx / conference talks"],
            "courses":  ["Building a Personal Brand (LinkedIn Learning)", "Grant Writing (Coursera)"],
            "projects": ["Write 5 educational blog posts", "Apply to speak at a local event or webinar"],
            "milestone": "Land a teaching role, tutoring clients, or online course sales",
        },
    ],

    "Entrepreneur": [
        {
            "month": 1, "theme": "Startup Fundamentals",
            "icon": "🏗️", "color": "#6C63FF",
            "skills":   ["Problem-solution fit", "Customer interviews", "Business model canvas", "MVP mindset"],
            "courses":  ["YC Startup School (free)", "The Lean Startup (book)", "Zero to One (book)"],
            "projects": ["Run 10 customer discovery interviews", "Complete a Business Model Canvas for your idea"],
            "milestone": "Validate a problem worth solving with real users",
        },
        {
            "month": 2, "theme": "Building & Testing",
            "icon": "⚙️", "color": "#43E6C5",
            "skills":   ["No-code tools (Bubble, Webflow)", "Landing page creation", "Growth hacking basics", "Unit economics"],
            "courses":  ["Bubble.io crash course", "Webflow University", "GrowthHackers resources"],
            "projects": ["Ship a no-code MVP to 10 beta users", "Build a landing page and collect 50 emails"],
            "milestone": "Get first 10 users / customers (even unpaid)",
        },
        {
            "month": 3, "theme": "Growth & Fundraising",
            "icon": "🚀", "color": "#FF6584",
            "skills":   ["Pitching & storytelling", "Financial modelling basics", "Product-market fit signals", "Community building"],
            "courses":  ["Pitching to VCs (First Round Capital blog)", "Financial Modelling (CFI)", "Indie Hackers"],
            "projects": ["Create a pitch deck (10 slides)", "Present to 3 angel investors or mentors"],
            "milestone": "Reach ₹10K / $500 in revenue or secure first investment conversation",
        },
        {
            "month": 4, "theme": "Scale & Systematise",
            "icon": "🏆", "color": "#FFB347",
            "skills":   ["Team building", "OKRs & goal setting", "Legal basics (incorporation)", "PR & media outreach"],
            "courses":  ["Scaling Up (book)", "Stripe Atlas resources", "PR for Startups (YouTube)"],
            "projects": ["Hire or onboard first team member / collaborator", "Apply to an accelerator (YC, Techstars)"],
            "milestone": "Incorporate business or apply to a top accelerator programme",
        },
    ],
}

# Fallback for any career not explicitly listed
DEFAULT_ROADMAP = ROADMAPS["Software Engineer"]


def get_roadmap(career: str) -> List[Dict[str, Any]]:
    """
    Return the 4-month learning roadmap for a given career.

    Args:
        career: Career title string.

    Returns:
        List of 4 month-dictionaries, each containing theme, skills, courses, projects, and milestone.
    """
    return ROADMAPS.get(career, DEFAULT_ROADMAP)
