
import streamlit as st
import pandas as pd
import ast
import os
import html

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CareerPath AI",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data(filename):
    path = os.path.join(BASE_DIR, filename)

    if os.path.exists(path):
        return pd.read_csv(path)

    return pd.DataFrame()


students = load_data("student_profiles.csv")
recommendations = load_data("career_readiness_report.csv")
skill_gaps = load_data("personalized_skill_gap_analysis.csv")
roadmap = load_data("personalized_learning_roadmap.csv")
evidence = load_data("student_evidence_summary.csv")


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def parse_list(value):
    if isinstance(value, list):
        return value

    if pd.isna(value):
        return []

    try:
        result = ast.literal_eval(str(value))
        return result if isinstance(result, list) else [str(value)]
    except:
        return [x.strip() for x in str(value).split(",") if x.strip()]


def get_student_data(df, student_id):
    if df.empty or "student_id" not in df.columns:
        return pd.DataFrame()

    return df[df["student_id"].astype(str) == str(student_id)].copy()


def safe_number(value, default=0):
    try:
        return float(value)
    except:
        return default


def show_chips(items, color="#EEF2FF"):
    items = parse_list(items)

    if not items:
        st.caption("No items available.")

    chips = ""
    for item in items:
        item = html.escape(str(item))
        chips += f"""
        <span style="
            display:inline-block;
            background:{color};
            color:#3730A3;
            padding:7px 12px;
            margin:4px 5px 4px 0;
            border-radius:20px;
            font-size:13px;
            font-weight:500;">
            {item}
        </span>
        """

    st.markdown(chips, unsafe_allow_html=True)


def section_heading(title, subtitle=None):
    st.markdown(f"<h2 class='section-title'>{title}</h2>", unsafe_allow_html=True)

    if subtitle:
        st.markdown(
            f"<p class='section-subtitle'>{subtitle}</p>",
            unsafe_allow_html=True
        )


# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F7F8FC;
    color: #1E293B;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E8EAF2;
}

[data-testid="stSidebar"] h1 {
    color: #4338CA;
}

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #1E1B4B;
    letter-spacing: -1px;
}

.main-subtitle {
    font-size: 15px;
    color: #64748B;
    margin-top: -12px;
}

.hero {
    background: linear-gradient(120deg, #312E81, #4F46E5, #0F766E);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 32px;
    margin-bottom: 8px;
}

.hero p {
    color: #E0E7FF;
    font-size: 15px;
}

.section-title {
    color: #1E1B4B;
    font-size: 24px;
    font-weight: 750;
    margin-top: 18px;
    margin-bottom: 4px;
}

.section-subtitle {
    color: #64748B;
    font-size: 14px;
    margin-bottom: 20px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 16px;
    border: 1px solid #E8EAF2;
    box-shadow: 0 2px 8px rgba(15,23,42,0.03);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
}

div[data-testid="stMetricValue"] {
    color: #3730A3;
    font-weight: 750;
}

div.stButton > button {
    border-radius: 10px;
    border: 1px solid #D9DDF0;
    font-weight: 600;
}

div.stButton > button:hover {
    border-color: #4F46E5;
    color: #4338CA;
}

.role-card {
    background: white;
    border: 1px solid #E5E7EB;
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 15px;
}

.role-card h3 {
    color: #312E81;
    margin-bottom: 8px;
}

.role-score {
    font-size: 27px;
    font-weight: 800;
    color: #4338CA;
}

.info-card {
    background: white;
    border: 1px solid #E5E7EB;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 12px;
}

.small-note {
    color: #64748B;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# CHECK DATA
# --------------------------------------------------

if students.empty:
    st.error("Student profiles could not be loaded. Check your CSV files.")
    st.stop()

if recommendations.empty:
    st.error("Career readiness report could not be loaded.")
    st.stop()

student_ids = students["student_id"].astype(str).tolist()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("# 🎯 CareerPath AI")
    st.caption("Your personal career intelligence platform")

    st.divider()

    selected_student = st.selectbox(
        "Select demo student",
        student_ids
    )

    st.caption("Demo mode · Synthetic student profiles")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠  My Dashboard",
            "👤  My Profile",
            "🚀  Explore Careers",
            "🧩  My Skill Gaps",
            "📚  Learning Path",
            "📈  My Progress",
            "ℹ️  About CareerPath"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.caption("CAREERPATH AI")
    st.caption("Discover your direction. Build your future.")


# --------------------------------------------------
# GET CURRENT STUDENT DATA
# --------------------------------------------------

student = students[
    students["student_id"].astype(str) == selected_student
].iloc[0]

student_recommendations = get_student_data(
    recommendations, selected_student
)

student_gaps = get_student_data(
    skill_gaps, selected_student
)

student_roadmap = get_student_data(
    roadmap, selected_student
)

student_evidence = get_student_data(
    evidence, selected_student
)

if not student_recommendations.empty:
    student_recommendations = student_recommendations.sort_values(
        "hybrid_score",
        ascending=False
    )


# --------------------------------------------------
# PAGE 1: DASHBOARD
# --------------------------------------------------

if page == "🏠  My Dashboard":

    st.markdown(f"""
    <div class="hero">
        <h1>Welcome back! 👋</h1>
        <p>Your career journey starts with understanding your strengths
        and knowing what to improve next.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        f"<div class='main-title'>Your Career Overview</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        f"<p class='main-subtitle'>Here is your current career readiness snapshot.</p>",
        unsafe_allow_html=True
    )

    top_role = (
        student_recommendations.iloc[0]
        if not student_recommendations.empty
        else None
    )

    total_skills = len(parse_list(student.get("skills", [])))

    if top_role is not None:
        coverage = safe_number(top_role.get("skill_coverage", 0))
        readiness = str(top_role.get("readiness_category", "Not available"))
        role_name = str(top_role.get("recommended_role", "Not available"))
    else:
        coverage = 0
        readiness = "Not available"
        role_name = "Not available"

    total_learning = len(student_roadmap)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Skills listed", total_skills)
    c2.metric("Top role coverage", f"{coverage:.1f}%")
    c3.metric("Learning items", total_learning)
    c4.metric("Readiness category", readiness)

    st.write("")

    section_heading(
        "Your suggested career direction",
        "Based on your listed skills and the platform's recommendation prototype."
    )

    if top_role is not None:

        st.markdown(f"""
        <div class="info-card">
            <p style="color:#64748B; margin-bottom:5px;">YOUR TOP RECOMMENDED ROLE</p>
            <h2 style="color:#312E81; margin-top:0;">{html.escape(role_name)}</h2>
            <p style="color:#64748B;">Skill checklist coverage</p>
            <div class="role-score">{coverage:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)

        st.progress(min(max(coverage / 100, 0), 1))

    else:
        st.info("No career recommendations are available for this student.")

    section_heading("Your top career matches")

    if not student_recommendations.empty:

        cols = st.columns(min(3, len(student_recommendations)))

        for index, (_, row) in enumerate(
            student_recommendations.head(3).iterrows()
        ):

            with cols[index]:
                role = str(row.get("recommended_role", "Career role"))
                score = safe_number(row.get("hybrid_score", 0))
                skill_score = safe_number(row.get("skill_coverage", 0))

                st.markdown(f"""
                <div class="role-card">
                    <h3>{html.escape(role)}</h3>
                    <div class="role-score">{score:.1f}</div>
                    <p style="color:#64748B;font-size:12px;">
                        Hybrid recommendation score
                    </p>
                    <hr>
                    <p style="color:#64748B;font-size:13px;">
                        Skill checklist coverage: <b>{skill_score:.1f}%</b>
                    </p>
                </div>
                """, unsafe_allow_html=True)

    section_heading("Start improving today")

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="info-card">
            <h3 style="color:#4338CA;">🧩 Understand your skill gaps</h3>
            <p style="color:#64748B;">
            See which skills are already listed in your profile and
            which skills appear in your selected role's checklist.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card">
            <h3 style="color:#0F766E;">📚 Follow your learning path</h3>
            <p style="color:#64748B;">
            Explore learning resources for skills identified as gaps.
            </p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# PAGE 2: STUDENT PROFILE
# --------------------------------------------------

elif page == "👤  My Profile":

    section_heading(
        "My Profile",
        "Your education, skills, experience and career interests."
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### 🎓 Education")
        st.markdown(
            f"<div class='info-card'><b>{html.escape(str(student.get('education', 'Not available')))}</b><br>"
            f"<span style='color:#64748B;'>Year {html.escape(str(student.get('year', 'N/A')))}</span></div>",
            unsafe_allow_html=True
        )

    with c2:
        st.markdown("### 🪪 Student ID")
        st.markdown(
            f"<div class='info-card'><b>{html.escape(selected_student)}</b><br>"
            "<span style='color:#64748B;'>Synthetic demo profile</span></div>",
            unsafe_allow_html=True
        )

    st.markdown("### 💻 My Skills")
    show_chips(student.get("skills", []))

    st.markdown("### 🛠️ My Projects")
    show_chips(student.get("projects", []), "#ECFDF5")

    st.markdown("### 💼 Internship Experience")
    show_chips(student.get("internships", []), "#F0FDFA")

    st.markdown("### 📜 Certifications")
    show_chips(student.get("certifications", []), "#FEF3C7")

    st.markdown("### 🎯 Preferred Career Roles")
    show_chips(student.get("preferred_roles", []), "#FCE7F3")

    st.info(
        "This demo version displays existing sample profiles. "
        "Profile editing and real student registration have not been implemented yet."
    )


# --------------------------------------------------
# PAGE 3: CAREER RECOMMENDATIONS
# --------------------------------------------------

elif page == "🚀  Explore Careers":

    section_heading(
        "Explore Careers",
        "Discover roles that may align with your current profile."
    )

    if student_recommendations.empty:

        st.warning("No recommendations found.")

    else:

        for index, (_, row) in enumerate(
            student_recommendations.iterrows()
        ):

            role = str(row.get("recommended_role", "Career role"))
            skill_score = safe_number(row.get("skill_coverage", 0))
            semantic_score = safe_number(row.get("semantic_score", 0))
            hybrid_score = safe_number(row.get("hybrid_score", 0))
            preference = row.get("preference_match", False)

            if isinstance(preference, str):
                preference = preference.lower() == "true"

            preference_text = (
                "Matches your stated preference"
                if preference
                else "Not listed as a stated preference"
            )

            with st.container(border=True):

                left, right = st.columns([3, 1])

                with left:
                    st.subheader(f"{index + 1}. {role}")
                    st.caption(preference_text)

                with right:
                    st.markdown(
                        f"<div class='role-score'>{hybrid_score:.1f}</div>",
                        unsafe_allow_html=True
                    )
                    st.caption("Hybrid score")

                m1, m2 = st.columns(2)

                m1.metric("Skill checklist coverage", f"{skill_score:.1f}%")
                m2.metric("Semantic similarity", f"{semantic_score:.1f}")

                st.progress(min(max(skill_score / 100, 0), 1))

                st.caption(
                    "These scores are experimental recommendation indicators, "
                    "not probabilities of getting hired."
                )


# --------------------------------------------------
# PAGE 4: SKILL GAP ANALYSIS
# --------------------------------------------------

elif page == "🧩  My Skill Gaps":

    section_heading(
        "My Skill Gap Analysis",
        "Understand which checklist skills match your current profile."
    )

    if student_gaps.empty:

        st.warning("No skill-gap records are available.")

    else:

        available_roles = student_gaps["career_role"].dropna().unique().tolist()

        selected_role = st.selectbox(
            "Choose a career role",
            available_roles
        )

        selected_gap = student_gaps[
            student_gaps["career_role"] == selected_role
        ].iloc[0]

        coverage = safe_number(
            selected_gap.get("core_skill_coverage", 0)
        )

        st.markdown(f"### {selected_role}")

        st.metric("Core skill checklist coverage", f"{coverage:.1f}%")
        st.progress(min(max(coverage / 100, 0), 1))

        c1, c2 = st.columns(2)

        with c1:
            st.markdown("### ✅ Skills already listed")
            show_chips(
                selected_gap.get("matched_core_skills", []),
                "#DCFCE7"
            )

        with c2:
            st.markdown("### 🎯 Skills to work on")
            show_chips(
                selected_gap.get("missing_core_skills", []),
                "#FEE2E2"
            )

        st.divider()

        c3, c4 = st.columns(2)

        with c3:
            st.markdown("### Additional skills matched")
            show_chips(
                selected_gap.get("matched_additional_skills", [])
            )

        with c4:
            st.markdown("### Additional skills to explore")
            show_chips(
                selected_gap.get("missing_additional_skills", []),
                "#FEF3C7"
            )

        st.caption(
            "A listed skill is not automatically verified. "
            "This analysis compares profile entries with a prototype role checklist."
        )


# --------------------------------------------------
# PAGE 5: LEARNING ROADMAP
# --------------------------------------------------

elif page == "📚  Learning Path":

    section_heading(
        "Your Learning Path",
        "Explore resources connected to the skills identified in your gap analysis."
    )

    if student_roadmap.empty:

        st.info("No learning roadmap is available for this student.")

    else:

        role_options = student_roadmap["career_role"].dropna().unique().tolist()

        chosen_role = st.selectbox(
            "Choose your target career",
            role_options
        )

        filtered_roadmap = student_roadmap[
            student_roadmap["career_role"] == chosen_role
        ]

        high_priority = filtered_roadmap[
            filtered_roadmap["priority"].astype(str).str.lower() == "high"
        ]

        medium_priority = filtered_roadmap[
            filtered_roadmap["priority"].astype(str).str.lower() == "medium"
        ]

        st.metric("Skills to learn in this roadmap", len(filtered_roadmap))

        if not high_priority.empty:

            st.markdown("### 🔴 Focus first")

            for _, item in high_priority.iterrows():

                with st.container(border=True):

                    st.subheader(str(item.get("skill_to_learn", "Skill")))

                    st.caption(
                        f"{item.get('platform', 'Learning resource')} · "
                        f"{item.get('priority', 'High')} priority"
                    )

                    st.write(str(item.get("resource", "")))

                    url = item.get("resource_url", "")

                    if pd.notna(url) and str(url).startswith("http"):
                        st.markdown(f"[Open learning resource]({url})")

        if not medium_priority.empty:

            st.markdown("### 🟡 Learn next")

            for _, item in medium_priority.iterrows():

                with st.container(border=True):

                    st.subheader(str(item.get("skill_to_learn", "Skill")))

                    st.caption(
                        f"{item.get('platform', 'Learning resource')} · "
                        f"{item.get('priority', 'Medium')} priority"
                    )

                    st.write(str(item.get("resource", "")))

                    url = item.get("resource_url", "")

                    if pd.notna(url) and str(url).startswith("http"):
                        st.markdown(f"[Open learning resource]({url})")

        st.info(
            "Priority labels are prototype recommendations, not verified "
            "industry rankings or deadlines."
        )


# --------------------------------------------------
# PAGE 6: PROGRESS AND EVIDENCE
# --------------------------------------------------

elif page == "📈  My Progress":

    section_heading(
        "My Progress",
        "Review the evidence currently recorded in your demo profile."
    )

    if student_evidence.empty:

        st.info("No evidence summary is available.")

    else:

        record = student_evidence.iloc[0]

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total evidence records",
            int(safe_number(record.get("total_evidence", 0)))
        )

        c2.metric(
            "Self-declared",
            int(safe_number(record.get("self_declared_count", 0)))
        )

        c3.metric(
            "Verified",
            int(safe_number(record.get("verified_count", 0)))
        )

        st.markdown("### Evidence breakdown")

        evidence_chart = pd.DataFrame({
            "Evidence type": [
                "Self-declared",
                "Project-supported",
                "Verified"
            ],
            "Records": [
                safe_number(record.get("self_declared_count", 0)),
                safe_number(record.get("project_supported_count", 0)),
                safe_number(record.get("verified_count", 0))
            ]
        }).set_index("Evidence type")

        st.bar_chart(evidence_chart)

        st.caption(
            "The current synthetic profiles mainly contain self-declared skills. "
            "Projects and internships are not yet mapped to individual skills, "
            "and no real credential verification is connected."
        )

    st.divider()

    st.markdown("### Your current career recommendations")

    if not student_recommendations.empty:

        display_cols = [
            col for col in [
                "recommended_role",
                "skill_coverage",
                "hybrid_score",
                "readiness_category"
            ]
            if col in student_recommendations.columns
        ]

        st.dataframe(
            student_recommendations[display_cols],
            use_container_width=True,
            hide_index=True
        )


# --------------------------------------------------
# PAGE 7: ABOUT AND METHODOLOGY
# --------------------------------------------------

elif page == "ℹ️  About CareerPath":

    section_heading(
        "About CareerPath AI",
        "An AI-assisted prototype for career exploration and skill-gap awareness."
    )

    st.markdown("""
    <div class="info-card">
        <h3 style="color:#4338CA;">🎯 What does CareerPath AI do?</h3>
        <p>
        CareerPath AI compares a student's listed skills and profile information
        with prototype career-role descriptions and skill checklists.
        It then presents possible career directions, skill gaps and learning resources.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### How the platform works")

    steps = [
        ("01", "Student Profile", "Collects education, listed skills, projects and interests."),
        ("02", "Skill Normalization", "Maps selected variations of skill names to common labels."),
        ("03", "Career Matching", "Combines checklist coverage and semantic similarity."),
        ("04", "Skill Gap Analysis", "Compares listed skills with the selected role checklist."),
        ("05", "Learning Roadmap", "Connects identified gaps with learning resources."),
        ("06", "Evidence Summary", "Displays the evidence types recorded in the demo profile.")
    ]

    for number, title, description in steps:

        st.markdown(f"""
        <div class="info-card">
            <span style="color:#6366F1;font-weight:800;">{number}</span>
            <b style="color:#312E81;"> &nbsp; {title}</b>
            <p style="color:#64748B;margin-bottom:0;">{description}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Important limitations")

    st.warning("""
    - The student profiles are synthetic demonstration records, not real student data.
    - The occupational software dataset is based on US O*NET data, not live Indian vacancies.
    - The role checklists are prototype definitions and are not validated hiring requirements.
    - Recommendation scores are not probabilities of employment or measures of actual proficiency.
    - Self-declared skills are not automatically verified.
    - This version does not include real student registration, authentication or profile editing.
    """)

    st.markdown("### Our goal")

    st.write(
        "To help students understand possible career directions, identify areas "
        "to improve and discover learning resources through a single platform."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<p style="text-align:center;color:#94A3B8;font-size:12px;">
CareerPath AI · Career Readiness & Skill-Gap Intelligence Prototype
</p>
""", unsafe_allow_html=True)
