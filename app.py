
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from pathlib import Path
from io import BytesIO
from html import escape
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# ============================================================
# CAREER COMPASS AI - ADVANCED VERSION
# ============================================================

st.set_page_config(
    page_title="Career Compass AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- DARK PURPLE THEME ----------------

st.markdown("""
<style>
.stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background-color:#0B0F19 !important;
    color:#E5E7EB !important;
}
[data-testid="stSidebar"],
[data-testid="stSidebarContent"] {
    background-color:#080C14 !important;
}
.stApp h1,.stApp h2,.stApp h3,.stApp p,
.stApp label,.stApp li,.stApp span {
    color:#E5E7EB !important;
}
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stChatMessage"] {
    background-color:#111827 !important;
    border-color:#374151 !important;
}
.stApp input,.stApp textarea,
[data-baseweb="select"] > div {
    background-color:#111827 !important;
    color:#FFFFFF !important;
}
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background-color:#6366F1 !important;
    color:#FFFFFF !important;
    border-radius:8px !important;
    border:0 !important;
}
.hero {
    background:linear-gradient(120deg,#171B35,#111827);
    border:1px solid #45406F;
    border-radius:16px;
    padding:28px;
    margin-bottom:20px;
}
.small-note {
    color:#A5B4FC;
    font-size:0.9rem;
}
</style>
""", unsafe_allow_html=True)


# ---------------- CAREER DATABASE ----------------

CAREERS = {
    "AI/ML Engineer": {
        "skills": [
            "Python", "Mathematics", "Statistics",
            "Machine Learning", "Deep Learning",
            "Artificial Intelligence", "Data Analysis"
        ],
        "interests": ["AI", "Coding", "Data Analysis", "Research"],
        "roadmap": [
            "Python Basics",
            "Mathematics and Statistics",
            "NumPy and Pandas",
            "Machine Learning",
            "Deep Learning",
            "Build an AI/ML Project"
        ],
        "description":
            "Develop intelligent systems and machine-learning applications.",
        "resources": [
            ("Python for Everybody",
             "https://www.coursera.org/specializations/python"),
            ("Machine Learning Specialization",
             "https://www.coursera.org/specializations/machine-learning-introduction"),
            ("Kaggle Learn", "https://www.kaggle.com/learn")
        ]
    },

    "Software Developer": {
        "skills": [
            "C/C++", "Java", "Python", "Problem Solving",
            "Programming", "Software Development", "Computer Science"
        ],
        "interests": ["Coding", "Software", "Problem Solving"],
        "roadmap": [
            "Programming Basics",
            "Problem Solving",
            "Data Structures",
            "Algorithms",
            "Git and Testing",
            "Build a Software Project"
        ],
        "description":
            "Build, test and maintain software applications.",
        "resources": [
            ("CS50x", "https://cs50.harvard.edu/x/"),
            ("GitHub Skills", "https://skills.github.com/"),
            ("GeeksforGeeks DSA",
             "https://www.geeksforgeeks.org/data-structures/")
        ]
    },

    "Data Scientist": {
        "skills": [
            "Python", "SQL", "Statistics", "Data Analysis",
            "Excel", "Mathematics", "Data Science"
        ],
        "interests": ["Data Analysis", "Mathematics", "Research"],
        "roadmap": [
            "Python Basics",
            "Statistics",
            "Data Cleaning",
            "SQL",
            "Data Visualisation",
            "Machine Learning Project"
        ],
        "description":
            "Analyse data, discover patterns and build data-driven models.",
        "resources": [
            ("Kaggle Learn", "https://www.kaggle.com/learn"),
            ("SQLBolt", "https://sqlbolt.com/"),
            ("StatQuest", "https://statquest.org/")
        ]
    },

    "Cyber Security Analyst": {
        "skills": [
            "Cyber Security", "Networking", "Linux",
            "Python", "Problem Solving", "Computer Science"
        ],
        "interests": ["Cyber Security", "Networks", "Investigation"],
        "roadmap": [
            "Networking Basics",
            "Linux Basics",
            "Security Fundamentals",
            "Defensive Security Concepts",
            "Practice in a Legal Lab",
            "Security Project"
        ],
        "description":
            "Help protect computer systems, applications and networks.",
        "resources": [
            ("Cisco Networking Basics", "https://www.netacad.com/"),
            ("Linux Journey", "https://linuxjourney.com/"),
            ("TryHackMe - Learning", "https://tryhackme.com/")
        ]
    },

    "UI/UX Designer": {
        "skills": [
            "UI/UX Design", "Design", "Creativity", "Communication"
        ],
        "interests": ["Design", "Creativity", "User Experience"],
        "roadmap": [
            "Design Fundamentals",
            "User Research",
            "Wireframes",
            "Prototyping",
            "Usability Testing",
            "Portfolio Project"
        ],
        "description":
            "Design useful, accessible and user-friendly digital experiences.",
        "resources": [
            ("Figma Learn",
             "https://help.figma.com/hc/en-us/categories/360002051613-Learn-design"),
            ("Google UX Design",
             "https://www.coursera.org/professional-certificates/google-ux-design"),
            ("Nielsen Norman Group", "https://www.nngroup.com/articles/")
        ]
    },

    "Web Developer": {
        "skills": [
            "HTML", "CSS", "JavaScript", "Web Development", "Design"
        ],
        "interests": ["Web Development", "Coding", "Design", "Creativity"],
        "roadmap": [
            "HTML Basics",
            "CSS and Layouts",
            "JavaScript",
            "Responsive Design",
            "Git and Deployment",
            "Build a Website"
        ],
        "description":
            "Create and maintain websites and web applications.",
        "resources": [
            ("MDN Web Docs", "https://developer.mozilla.org/"),
            ("freeCodeCamp", "https://www.freecodecamp.org/"),
            ("The Odin Project", "https://www.theodinproject.com/")
        ]
    },

    "Data Analyst": {
        "skills": [
            "Python", "SQL", "Excel", "Statistics",
            "Data Analysis", "Communication"
        ],
        "interests": ["Data Analysis", "Research", "Mathematics"],
        "roadmap": [
            "Excel Basics",
            "SQL",
            "Python for Data Analysis",
            "Statistics",
            "Data Visualisation",
            "Analysis Project"
        ],
        "description":
            "Collect, clean and interpret data to support better decisions.",
        "resources": [
            ("Excel Training", "https://support.microsoft.com/excel"),
            ("SQLBolt", "https://sqlbolt.com/"),
            ("Kaggle Learn", "https://www.kaggle.com/learn")
        ]
    }
}


# ---------------- LOAD MACHINE LEARNING MODEL ----------------

@st.cache_resource
def load_model():

    model_file = Path("career_model.pkl")
    encoder_file = Path("skill_encoder.pkl")

    if not model_file.exists() or not encoder_file.exists():
        return None, None, "Model files are missing. Run train_model.py first."

    try:
        model = joblib.load(model_file)
        encoder = joblib.load(encoder_file)

        return model, encoder, None

    except Exception as exc:
        return None, None, f"Could not load model files: {exc}"


model, encoder, model_error = load_model()


# ---------------- SESSION STATE ----------------

def init_state():

    defaults = {
        "assessment": None,
        "completed_steps": {},
        "chat_messages": [],
        "quiz_result": None,
        "quiz_answers": {}
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value


init_state()


# ---------------- MACHINE LEARNING PREDICTION ----------------

def predict_careers(selected_features):

    if model is None or encoder is None:
        return []

    known = set(str(x) for x in encoder.classes_)

    features = sorted(
        set(str(x).strip() for x in selected_features) & known
    )

    if not features:
        return []

    vector = encoder.transform([features])

    if hasattr(model, "predict_proba"):

        values = model.predict_proba(vector)[0]
        labels = list(model.classes_)

        ranked = sorted(
            zip(labels, values),
            key=lambda pair: pair[1],
            reverse=True
        )

        return [
            {
                "Career": str(label),
                "Model Vote Share": round(float(score) * 100, 1)
            }
            for label, score in ranked[:3]
        ]

    prediction = model.predict(vector)[0]

    return [
        {
            "Career": str(prediction),
            "Model Vote Share": None
        }
    ]


# ---------------- CAREER MATCH CALCULATION ----------------

def calculate_match(selected_features):

    chosen = {
        str(item).strip().lower()
        for item in selected_features
    }

    rows = []

    for career, info in CAREERS.items():

        required = {x.lower() for x in info["skills"]}
        preferred = {x.lower() for x in info["interests"]}

        skill_score = (
            len(chosen & required) / len(required) * 100
            if required else 0
        )

        interest_score = (
            len(chosen & preferred) / len(preferred) * 100
            if preferred else 0
        )

        score = round(
            0.7 * skill_score + 0.3 * interest_score
        )

        rows.append({
            "Career": career,
            "Skill Match": round(skill_score),
            "Interest Match": round(interest_score),
            "Match Score": score
        })

    return (
        pd.DataFrame(rows)
        .sort_values("Match Score", ascending=False)
        .reset_index(drop=True)
    )


# ---------------- SKILL GAP ANALYSIS ----------------

def get_skill_gaps(career, selected_features):

    selected = {x.lower() for x in selected_features}

    required = CAREERS[career]["skills"]

    present = [
        x for x in required
        if x.lower() in selected
    ]

    missing = [
        x for x in required
        if x.lower() not in selected
    ]

    readiness = (
        round(len(present) / len(required) * 100)
        if required else 0
    )

    return present, missing, readiness


# ---------------- PDF REPORT GENERATION ----------------

def create_pdf(assessment):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    results = assessment["results"]

    top_match = results.iloc[0]["Career"]

    ml_rankings = assessment.get("ml_rankings", [])

    selected = assessment["features"]

    _, gaps, readiness = get_skill_gaps(top_match, selected)

    story = [
        Paragraph("Career Compass AI", styles["Title"]),
        Paragraph(
            "Personal Career Guidance Report",
            styles["Heading2"]
        ),
        Spacer(1, 12),

        Paragraph(
            f"Top skill-based match: {escape(top_match)} "
            f"({int(results.iloc[0]['Match Score'])}%)",
            styles["Heading2"]
        ),

        Paragraph(
            escape(CAREERS[top_match]["description"]),
            styles["BodyText"]
        ),

        Spacer(1, 10),

        Paragraph(
            f"Career readiness based on listed skills: {readiness}%",
            styles["BodyText"]
        ),

        Spacer(1, 10),

        Paragraph(
            "Top 3 Rule-Based Career Matches",
            styles["Heading2"]
        )
    ]

    table_data = [
        ["Career", "Skill", "Interest", "Match"]
    ]

    for _, row in results.head(3).iterrows():

        table_data.append([
            str(row["Career"]),
            f"{row['Skill Match']}%",
            f"{row['Interest Match']}%",
            f"{row['Match Score']}%"
        ])

    table = Table(
        table_data,
        repeatRows=1,
        colWidths=[190, 75, 75, 75]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#3730A3")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 7)
        ])
    )

    story.extend([table, Spacer(1, 12)])

    if ml_rankings:

        story.append(
            Paragraph(
                "Random Forest Model Suggestions",
                styles["Heading2"]
            )
        )

        for item in ml_rankings:

            share = (
                ""
                if item["Model Vote Share"] is None
                else f" — {item['Model Vote Share']}% model vote share"
            )

            story.append(
                Paragraph(
                    escape(item["Career"] + share),
                    styles["BodyText"]
                )
            )

        story.extend([
            Spacer(1, 10),
            Paragraph(
                "Model vote share is not a probability of career success.",
                styles["Italic"]
            )
        ])

    story.extend([
        Spacer(1, 8),
        Paragraph("Skills to Develop", styles["Heading2"])
    ])

    if gaps:

        for skill in gaps:

            story.append(
                Paragraph("• " + escape(skill), styles["BodyText"])
            )

    else:

        story.append(
            Paragraph(
                "All skills listed for this career were selected.",
                styles["BodyText"]
            )
        )

    story.extend([
        Spacer(1, 8),
        Paragraph(
            "Suggested Learning Roadmap",
            styles["Heading2"]
        )
    ])

    for index, step in enumerate(
        CAREERS[top_match]["roadmap"],
        start=1
    ):

        story.append(
            Paragraph(
                f"{index}. {escape(step)}",
                styles["BodyText"]
            )
        )

    doc.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.title("🎓 Career Compass AI")

    st.caption("AI-powered Career Guidance & Analysis")

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "Career Assessment",
            "AI Career Quiz",
            "Visualization Dashboard",
            "Career Comparison",
            "Career Readiness",
            "Learning Roadmap",
            "Learning Resources",
            "Career Assistant",
            "PDF Report"
        ]
    )

    st.divider()

    if model is not None:
        st.success("ML model loaded")
    else:
        st.warning("ML model not loaded")


# ============================================================
# HOME PAGE
# ============================================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Discover Your Career Path ✨</h1>
        <p>
        Understand your strengths, explore career options,
        identify skill gaps and build a learning plan.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    c1.metric("Career Paths", len(CAREERS))
    c2.metric("Project Modules", "10")
    c3.metric("Learning Roadmaps", len(CAREERS))

    st.subheader("Explore Career Compass AI")

    cards = st.columns(3)

    features = [
        (
            "🤖 AI Career Quiz",
            "Explore your interests through a short quiz."
        ),
        (
            "📊 Career Analytics",
            "Compare career matches and skill gaps."
        ),
        (
            "📚 Learning Resources",
            "Find useful learning links and roadmap steps."
        )
    ]

    for col, (heading, desc) in zip(cards, features):

        with col:
            st.markdown(f"### {heading}\n{desc}")

    st.subheader("How It Works")

    st.markdown("""
    1. Complete the career assessment or AI quiz.
    2. Review your top career matches.
    3. Compare required skills with your current skills.
    4. Follow a learning roadmap and resources.
    5. Download your career analysis report.
    """)

    if model_error:
        st.info(model_error)

    if st.session_state.assessment:
        st.success(
            "You have an assessment saved in this session. "
            "Open Career Assessment or PDF Report to review it."
        )


# ============================================================
# CAREER ASSESSMENT
# ============================================================

elif page == "Career Assessment":

    st.title("📝 Career Assessment")

    st.write(
        "Choose the skills, interests and favourite subjects "
        "that describe you."
    )

    if encoder is not None:
        options = sorted(str(x) for x in encoder.classes_)
    else:
        options = sorted({
            x
            for info in CAREERS.values()
            for x in info["skills"] + info["interests"]
        })

    with st.form("assessment_form"):

        selected = st.multiselect(
            "Your Skills, Interests & Favourite Subjects",
            options
        )

        submitted = st.form_submit_button(
            "Analyse My Career Match"
        )

    if submitted:

        if not selected:

            st.warning("Please select at least one item.")

        else:

            results = calculate_match(selected)

            rankings = predict_careers(selected)

            st.session_state.assessment = {
                "results": results,
                "features": selected,
                "ml_rankings": rankings
            }

            st.success("Your assessment is complete!")

    assessment = st.session_state.assessment

    if assessment:

        results = assessment["results"]

        st.subheader("Your Top 3 Career Matches")

        cols = st.columns(3)

        for col, (_, row) in zip(
            cols,
            results.head(3).iterrows()
        ):

            with col:

                st.metric(
                    row["Career"],
                    f"{row['Match Score']}%",
                    "Skill-based match"
                )

        st.caption(
            "These scores are based on overlap with the career "
            "skills and interests listed in this application. "
            "They are not employment probabilities."
        )

        st.subheader("Random Forest ML Recommendations")

        if assessment["ml_rankings"]:

            st.dataframe(
                pd.DataFrame(assessment["ml_rankings"]),
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Model vote share shows the fraction of Random Forest "
                "trees voting for a class. It is not a probability of "
                "career success, and the current small dataset limits reliability."
            )

        else:

            st.warning(
                "ML model unavailable or no selected features matched "
                "the model vocabulary. Check model files and training dataset."
            )

        fig = px.bar(
            results,
            x="Career",
            y="Match Score",
            color="Match Score",
            range_y=[0, 100],
            text="Match Score",
            title="Career Match Analysis"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B0F19",
            plot_bgcolor="#111827",
            font_color="#E5E7EB"
        )

        st.plotly_chart(fig, use_container_width=True)


# ============================================================
# AI CAREER QUIZ
# ============================================================

elif page == "AI Career Quiz":

    st.title("🧠 AI Career Interest Quiz")

    st.write(
        "Choose the option that sounds most interesting to you. "
        "This quiz is an exploratory guide, not a formal aptitude test."
    )

    questions = [
        (
            "Which activity would you enjoy most?",
            [
                "Building an intelligent model",
                "Creating an application",
                "Finding patterns in data",
                "Protecting systems",
                "Designing an interface",
                "Creating a website"
            ]
        ),
        (
            "Which task sounds most satisfying?",
            [
                "Training a machine-learning model",
                "Solving programming problems",
                "Making charts and reports",
                "Investigating security alerts",
                "Improving user experience",
                "Building interactive web pages"
            ]
        ),
        (
            "Which subject area interests you most?",
            [
                "Mathematics and AI",
                "Programming and algorithms",
                "Statistics and data",
                "Computer networks",
                "Design and creativity",
                "Web technologies"
            ]
        ),
        (
            "What kind of project would you choose?",
            [
                "An AI recommendation tool",
                "A desktop or mobile app",
                "A data analysis project",
                "A cyber safety project",
                "A prototype in Figma",
                "A responsive website"
            ]
        ),
        (
            "Which strength would you like to use most?",
            [
                "Analytical thinking",
                "Logical problem solving",
                "Working with information",
                "Careful investigation",
                "Visual creativity",
                "Building digital experiences"
            ]
        )
    ]

    answer_to_career = {
        0: "AI/ML Engineer",
        1: "Software Developer",
        2: "Data Analyst",
        3: "Cyber Security Analyst",
        4: "UI/UX Designer",
        5: "Web Developer"
    }

    with st.form("career_quiz"):

        answers = []

        for i, (question, choices) in enumerate(questions):

            answers.append(
                st.radio(
                    f"{i+1}. {question}",
                    choices,
                    key=f"quiz_{i}"
                )
            )

        quiz_submit = st.form_submit_button(
            "Get My Quiz Results"
        )

    if quiz_submit:

        counts = {
            career: 0
            for career in CAREERS
        }

        for i, answer in enumerate(answers):

            option_index = questions[i][1].index(answer)

            career = answer_to_career[option_index]

            counts[career] += 1

        quiz_df = pd.DataFrame([
            {
                "Career": k,
                "Quiz Points": v
            }
            for k, v in counts.items()
        ]).sort_values(
            "Quiz Points",
            ascending=False
        ).reset_index(drop=True)

        st.session_state.quiz_result = quiz_df

    if st.session_state.quiz_result is not None:

        quiz_df = st.session_state.quiz_result

        winner = quiz_df.iloc[0]

        st.subheader("Your Quiz Result")

        st.success(
            f"Your strongest quiz direction is: {winner['Career']}"
        )

        st.write(
            CAREERS[winner["Career"]]["description"]
        )

        st.dataframe(
            quiz_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "This result reflects your selected quiz answers only. "
            "Consider it alongside your skills, interests and real project experience."
        )


# ============================================================
# VISUALIZATION DASHBOARD
# ============================================================

elif page == "Visualization Dashboard":

    st.title("📊 Visualization Dashboard")

    assessment = st.session_state.assessment

    if not assessment:

        st.warning(
            "Complete Career Assessment to view your personalized dashboard."
        )

    else:

        results = assessment["results"]

        st.subheader("1. Career Match Analysis")

        fig = px.bar(
            results,
            x="Career",
            y="Match Score",
            color="Match Score",
            range_y=[0, 100],
            text="Match Score"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B0F19",
            plot_bgcolor="#111827",
            font_color="#E5E7EB"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("2. Skill Match vs Interest Match")

        melted = results.melt(
            id_vars="Career",
            value_vars=["Skill Match", "Interest Match"],
            var_name="Analysis Type",
            value_name="Score"
        )

        fig = px.bar(
            melted,
            x="Career",
            y="Score",
            color="Analysis Type",
            barmode="group",
            range_y=[0, 100]
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B0F19",
            plot_bgcolor="#111827",
            font_color="#E5E7EB"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("3. Selected Feature Distribution")

        feature_df = pd.DataFrame({
            "Feature": assessment["features"],
            "Selections": 1
        })

        fig = px.pie(
            feature_df,
            names="Feature",
            values="Selections",
            hole=0.4
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B0F19",
            font_color="#E5E7EB"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("4. Skill Gap Overview")

        chosen_career = st.selectbox(
            "Choose a career to inspect",
            list(CAREERS.keys()),
            key="dashboard_gap_career"
        )

        present, missing, readiness = get_skill_gaps(
            chosen_career,
            assessment["features"]
        )

        st.metric(
            f"{chosen_career} Readiness",
            f"{readiness}%"
        )

        gap_df = pd.DataFrame({
            "Skill": CAREERS[chosen_career]["skills"],
            "Status": [
                "Have selected" if x in present else "To learn"
                for x in CAREERS[chosen_career]["skills"]
            ]
        })

        fig = px.bar(
            gap_df,
            x="Skill",
            y=[1] * len(gap_df),
            color="Status",
            title="Skill Coverage"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B0F19",
            plot_bgcolor="#111827",
            font_color="#E5E7EB",
            yaxis_title="Skill indicator"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.write(
            "**Skills to develop:**",
            ", ".join(missing) if missing else "All listed skills selected."
        )

        if assessment["ml_rankings"]:

            st.subheader("5. Random Forest Suggestions")

            st.dataframe(
                pd.DataFrame(assessment["ml_rankings"]),
                use_container_width=True,
                hide_index=True
            )


# ============================================================
# CAREER COMPARISON
# ============================================================

elif page == "Career Comparison":

    st.title("⚖️ Interactive Career Comparison")

    names = list(CAREERS.keys())

    first = st.selectbox(
        "First Career",
        names,
        index=0,
        key="comparison_first"
    )

    second = st.selectbox(
        "Second Career",
        names,
        index=1,
        key="comparison_second"
    )

    if first == second:

        st.warning(
            "Select two different careers to compare."
        )

    else:

        left, right = st.columns(2)

        with left:

            st.subheader(first)

            st.write(CAREERS[first]["description"])

            st.write("**Required Skills**")

            for skill in CAREERS[first]["skills"]:
                st.markdown(f"- {skill}")

        with right:

            st.subheader(second)

            st.write(CAREERS[second]["description"])

            st.write("**Required Skills**")

            for skill in CAREERS[second]["skills"]:
                st.markdown(f"- {skill}")

        a = set(CAREERS[first]["skills"])
        b = set(CAREERS[second]["skills"])

        compare_df = pd.DataFrame({
            "Skill": sorted(a | b)
        })

        compare_df[first] = compare_df["Skill"].apply(
            lambda x: "Required" if x in a else "Not listed"
        )

        compare_df[second] = compare_df["Skill"].apply(
            lambda x: "Required" if x in b else "Not listed"
        )

        st.subheader("Skill Comparison Table")

        st.dataframe(
            compare_df,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# CAREER READINESS ANALYSIS
# ============================================================

elif page == "Career Readiness":

    st.title("🎯 Career Readiness Analysis")

    assessment = st.session_state.assessment

    if not assessment:

        st.warning(
            "Complete Career Assessment first to calculate your skill readiness."
        )

    else:

        career = st.selectbox(
            "Select your target career",
            list(CAREERS.keys()),
            key="readiness_career"
        )

        present, missing, score = get_skill_gaps(
            career,
            assessment["features"]
        )

        st.metric(
            "Skill Coverage",
            f"{score}%",
            f"{len(present)} of {len(CAREERS[career]['skills'])} listed skills selected"
        )

        st.progress(score)

        left, right = st.columns(2)

        with left:

            st.subheader("Skills You Selected")

            if present:

                for item in present:
                    st.markdown(f"- ✅ {item}")

            else:

                st.write("No listed skills selected yet.")

        with right:

            st.subheader("Skills to Develop")

            if missing:

                for item in missing:
                    st.markdown(f"- 📘 {item}")

            else:

                st.success(
                    "You selected all skills listed for this career."
                )

        status_df = pd.DataFrame({
            "Status": ["Selected", "To develop"],
            "Count": [len(present), len(missing)]
        })

        fig = px.pie(
            status_df,
            names="Status",
            values="Count",
            hole=0.55,
            title="Skill Coverage"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B0F19",
            font_color="#E5E7EB"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "This is a checklist-based learning indicator, "
            "not a professional employability assessment."
        )


# ============================================================
# LEARNING ROADMAP
# ============================================================

elif page == "Learning Roadmap":

    st.title("🗺️ Learning Roadmap")

    assessment = st.session_state.assessment

    default_career = "AI/ML Engineer"

    if assessment:
        default_career = assessment["results"].iloc[0]["Career"]

    careers = list(CAREERS.keys())

    default_index = (
        careers.index(default_career)
        if default_career in careers else 0
    )

    career = st.selectbox(
        "Choose Your Target Career",
        careers,
        index=default_index,
        key="roadmap_career"
    )

    steps = CAREERS[career]["roadmap"]

    if career not in st.session_state.completed_steps:
        st.session_state.completed_steps[career] = []

    completed = st.session_state.completed_steps[career]

    st.subheader(f"Roadmap for {career}")

    for index, step in enumerate(steps, start=1):

        done = st.checkbox(
            f"Step {index}: {step}",
            value=step in completed,
            key=f"{career}_{index}_{step}"
        )

        if done and step not in completed:
            completed.append(step)

        elif not done and step in completed:
            completed.remove(step)

    progress = round(
        len(completed) / len(steps) * 100
    )

    st.progress(progress)

    st.metric(
        "Learning Progress",
        f"{progress}%"
    )

    progress_df = pd.DataFrame({
        "Status": ["Completed", "Remaining"],
        "Steps": [
            len(completed),
            len(steps) - len(completed)
        ]
    })

    fig = px.pie(
        progress_df,
        names="Status",
        values="Steps",
        hole=0.5,
        title="Roadmap Completion"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B0F19",
        font_color="#E5E7EB"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Progress is stored in the active Streamlit session "
        "and resets when the session restarts."
    )


# ============================================================
# LEARNING RESOURCES
# ============================================================

elif page == "Learning Resources":

    st.title("📚 Career Learning Resources")

    assessment = st.session_state.assessment

    default_career = (
        assessment["results"].iloc[0]["Career"]
        if assessment else "AI/ML Engineer"
    )

    names = list(CAREERS.keys())

    career = st.selectbox(
        "Choose a career",
        names,
        index=names.index(default_career),
        key="resource_career"
    )

    st.write(CAREERS[career]["description"])

    st.subheader("Suggested Learning Roadmap")

    for number, step in enumerate(
        CAREERS[career]["roadmap"],
        start=1
    ):

        st.markdown(f"**{number}.** {step}")

    st.subheader("Learning Links")

    for title, url in CAREERS[career]["resources"]:

        st.markdown(f"- [{title}]({url})")

    st.caption(
        "These are suggested learning resources. "
        "Check each provider's current course details and availability."
    )


# ============================================================
# CAREER ASSISTANT
# ============================================================

elif page == "Career Assistant":

    st.title("💬 Career Assistant")

    st.caption(
        "Ask about careers, skills or learning roadmaps."
    )

    if not st.session_state.chat_messages:

        st.session_state.chat_messages.append({
            "role": "assistant",
            "content":
            "Hello! I can explain the careers listed in Career Compass AI. "
            "Ask me about AI/ML, Software Development, Data Science, "
            "Cybersecurity, UI/UX, Web Development or Data Analysis."
        })

    for message in st.session_state.chat_messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask about a career..."
    )

    if prompt:

        st.session_state.chat_messages.append({
            "role": "user",
            "content": prompt
        })

        text = prompt.lower()

        answer = (
            "I can provide details about: "
            + ", ".join(CAREERS.keys())
            + ". Ask about one career by name."
        )

        for career, info in CAREERS.items():

            if career.lower() in text:

                answer = (
                    f"## {career}\n\n"
                    f"{info['description']}\n\n"
                    f"**Skills:** {', '.join(info['skills'])}\n\n"
                    f"**Roadmap:** "
                    + " → ".join(info["roadmap"])
                    + "\n\n**Learning resources:**\n"
                    + "\n".join(
                        f"- [{name}]({url})"
                        for name, url in info["resources"]
                    )
                )

                break

        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    if st.button("Clear Chat"):

        st.session_state.chat_messages = []

        st.rerun()


# ============================================================
# ADVANCED PDF REPORT
# ============================================================

elif page == "PDF Report":

    st.title("📄 Advanced Career Analysis Report")

    assessment = st.session_state.assessment

    if not assessment:

        st.warning(
            "Complete Career Assessment before generating your report."
        )

    else:

        results = assessment["results"]

        top = results.iloc[0]["Career"]

        _, missing, readiness = get_skill_gaps(
            top,
            assessment["features"]
        )

        st.subheader("Report Preview")

        st.write("**Top skill-based match:**", top)

        st.write(
            "**Career readiness checklist:**",
            f"{readiness}%"
        )

        if assessment["ml_rankings"]:

            st.write(
                "**Random Forest suggestions:**",
                ", ".join(
                    x["Career"]
                    for x in assessment["ml_rankings"]
                )
            )

        st.dataframe(
            results.head(3),
            use_container_width=True,
            hide_index=True
        )

        st.write(
            "**Skills to develop:**",
            ", ".join(missing)
            if missing else "No listed skill gaps"
        )

        pdf_data = create_pdf(assessment)

        st.download_button(
            "Download Detailed Career Report (PDF)",
            data=pdf_data,
            file_name="Career_Compass_AI_Report.pdf",
            mime="application/pdf"
        )
