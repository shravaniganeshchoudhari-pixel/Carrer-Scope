import streamlit as st
import pandas as pd
import plotly.express as px

from analysis import analyze_student
from database import create_tables, add_student, add_assessment


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CareerScope",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_tables()


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #f7f5ff;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    padding: 35px;
    border-radius: 20px;
    background: linear-gradient(135deg, #6c4ab6, #8e6dcc);
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 42px;
    margin-bottom: 5px;
}

.hero p {
    font-size: 18px;
}

.card {
    padding: 25px;
    border-radius: 18px;
    background: white;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🎯 CareerScope")

st.sidebar.caption(
    "Know Your Skills • Find Your Gap • Build Your Career"
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Home",
        "📝 Career Assessment",
        "📊 Analytics Dashboard"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "CareerScope helps students understand "
    "their career readiness and skill gaps."
)


# =========================================================
# HOME
# =========================================================

if page == "🏠 Home":

    st.markdown("""
    <div class="hero">

        <h1>🎯 CareerScope</h1>

        <p>
        Know Your Skills • Find Your Gap • Build Your Career
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.title("Welcome to CareerScope 👋")

    st.write(
        "CareerScope is a career and skill-gap analytics platform "
        "that helps students understand how their current skills "
        "match the requirements of their desired career."
    )

    st.markdown("---")

    st.subheader("✨ What CareerScope Does")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="card">

        <h2>🎯</h2>

        <h3>Career Analysis</h3>

        <p>
        Compare your current skills with
        career-specific requirements.
        </p>

        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="card">

        <h2>📊</h2>

        <h3>Skill Gap Analysis</h3>

        <p>
        Identify weak skills and
        prioritize areas for improvement.
        </p>

        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="card">

        <h2>🚀</h2>

        <h3>Career Roadmap</h3>

        <p>
        Get a simple roadmap based
        on your identified skill gaps.
        </p>

        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("🔄 How CareerScope Works")

    steps = [
        ("1️⃣", "Enter Details", "Provide your name and education."),
        ("2️⃣", "Choose Career", "Select your desired career."),
        ("3️⃣", "Rate Skills", "Rate your current skills from 1–5."),
        ("4️⃣", "Analyze", "Calculate your career readiness."),
        ("5️⃣", "Find Gaps", "Identify skills that need improvement."),
        ("6️⃣", "Build Roadmap", "Follow your improvement plan.")
    ]

    cols = st.columns(3)

    for i, (number, title, description) in enumerate(steps):

        with cols[i % 3]:

            st.markdown(
                f"""
                <div class="card">

                <h2>{number}</h2>

                <h4>{title}</h4>

                <p>{description}</p>

                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("---")

    st.subheader("💡 Available Career Paths")

    career_df = pd.read_csv(
        "data/career_skills.csv"
    )

    careers = sorted(
        career_df["career"].unique()
    )

    cols = st.columns(len(careers))

    for i, career in enumerate(careers):

        with cols[i]:

            st.metric(
                "Career",
                career
            )


# =========================================================
# CAREER ASSESSMENT
# =========================================================

elif page == "📝 Career Assessment":

    st.markdown("""
    <div class="hero">

        <h1>📝 Career Assessment</h1>

        <p>
        Evaluate your current skills and discover
        your career readiness.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.subheader("👤 Student Information")

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Student Name",
            placeholder="Enter your name"
        )

    with col2:

        education = st.text_input(
            "Education",
            placeholder="Example: B.Sc Data Science"
        )

    st.markdown("---")

    career_df = pd.read_csv(
        "data/career_skills.csv"
    )

    careers = sorted(
        career_df["career"].unique()
    )

    career = st.selectbox(
        "🎯 Select Your Career Goal",
        careers
    )

    st.markdown("---")

    st.subheader("⭐ Rate Your Current Skills")

    st.caption(
        "1 = Beginner | 2 = Basic | 3 = Intermediate | "
        "4 = Advanced | 5 = Expert"
    )

    career_skills = career_df[
        career_df["career"] == career
    ]

    student_skills = {}

    for _, row in career_skills.iterrows():

        skill = row["skill"]

        student_skills[skill] = st.slider(
            skill,
            min_value=1,
            max_value=5,
            value=3,
            key=f"skill_{skill}"
        )

    st.markdown("---")

    analyze_button = st.button(
        "🔍 Analyze My Career",
        type="primary",
        use_container_width=True
    )

    # =====================================================
    # ANALYSIS
    # =====================================================

    if analyze_button:

        if not name.strip():

            st.warning(
                "⚠️ Please enter your name."
            )

        elif not education.strip():

            st.warning(
                "⚠️ Please enter your education."
            )

        else:

            result, readiness = analyze_student(
                career,
                student_skills
            )

            # -------------------------------------------------
            # SAVE STUDENT
            # -------------------------------------------------

            student_id = add_student(
                name,
                education,
                career
            )

            # -------------------------------------------------
            # SAVE ASSESSMENTS
            # -------------------------------------------------

            for _, row in result.iterrows():

                add_assessment(
                    student_id,
                    row["skill"],
                    int(row["current_level"]),
                    int(row["required_level"])
                )

            st.success(
                "🎉 Assessment completed successfully!"
            )

            st.markdown("---")

            # =================================================
            # READINESS
            # =================================================

            st.subheader(
                "📊 Your Career Readiness"
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "🎯 Career",
                    career
                )

            with col2:

                st.metric(
                    "📈 Readiness Score",
                    f"{readiness}%"
                )

            with col3:

                if readiness >= 80:
                    status = "Excellent"

                elif readiness >= 60:
                    status = "Good"

                elif readiness >= 40:
                    status = "Needs Improvement"

                else:
                    status = "Beginner"

                st.metric(
                    "📌 Status",
                    status
                )

            st.markdown("---")

            # =================================================
            # PROGRESS
            # =================================================

            st.subheader(
                "🎯 Career Readiness Progress"
            )

            st.progress(
                int(readiness)
            )

            st.write(
                f"You are currently **{readiness}% ready** "
                f"for the **{career}** career path."
            )

            st.markdown("---")

            # =================================================
            # SKILL CHART
            # =================================================

            st.subheader(
                "📈 Current Skills vs Required Skills"
            )

            chart_df = result[
                [
                    "skill",
                    "current_level",
                    "required_level"
                ]
            ].copy()

            chart_df = chart_df.melt(
                id_vars="skill",
                var_name="Level Type",
                value_name="Level"
            )

            chart_df["Level Type"] = chart_df[
                "Level Type"
            ].replace({
                "current_level": "Current Level",
                "required_level": "Required Level"
            })

            fig = px.bar(
                chart_df,
                x="skill",
                y="Level",
                color="Level Type",
                barmode="group",
                range_y=[0, 5],
                title=f"Skill Comparison — {career}"
            )

            fig.update_layout(
                xaxis_title="Skills",
                yaxis_title="Skill Level",
                legend_title="Level Type"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.markdown("---")

            # =================================================
            # SKILL GAPS
            # =================================================

            st.subheader(
                "⚠️ Your Skill Gaps"
            )

            gap_df = result[
                result["gap"] > 0
            ].sort_values(
                "gap",
                ascending=False
            )

            if gap_df.empty:

                st.success(
                    "🎉 Excellent! You currently meet "
                    "all required skill levels."
                )

            else:

                st.dataframe(
                    gap_df[
                        [
                            "skill",
                            "current_level",
                            "required_level",
                            "gap",
                            "status"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )

                st.markdown("---")

                # =================================================
                # PRIORITY SKILLS
                # =================================================

                st.subheader(
                    "🔥 Priority Skills"
                )

                high_priority = gap_df[
                    gap_df["gap"] >= 2
                ]

                if high_priority.empty:

                    st.info(
                        "You don't have any high-priority skill gaps."
                    )

                else:

                    for _, row in high_priority.iterrows():

                        st.warning(
                            f"🔥 **{row['skill']}** — "
                            f"Gap: {row['gap']} level(s)"
                        )

                st.markdown("---")

                # =================================================
                # ROADMAP
                # =================================================

                st.subheader(
                    "🚀 Recommended Career Roadmap"
                )

                for index, (_, row) in enumerate(
                    gap_df.iterrows(),
                    start=1
                ):

                    st.write(
                        f"**Step {index}:** Improve "
                        f"**{row['skill']}** from "
                        f"{row['current_level']}/5 to "
                        f"{row['required_level']}/5."
                    )

            # =================================================
            # DOWNLOAD REPORT
            # =================================================

            st.markdown("---")

            st.subheader(
                "📥 Download Your Assessment Report"
            )

            report_df = result.copy()

            report_df["Student"] = name
            report_df["Career"] = career
            report_df["Readiness Score"] = readiness

            report_df = report_df[
                [
                    "Student",
                    "Career",
                    "Readiness Score",
                    "skill",
                    "category",
                    "current_level",
                    "required_level",
                    "gap",
                    "status"
                ]
            ]

            report_df = report_df.rename(columns={
                "skill": "Skill",
                "category": "Category",
                "current_level": "Current Level",
                "required_level": "Required Level",
                "gap": "Skill Gap",
                "status": "Status"
            })

            csv_report = report_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download Skill Gap Report",
                data=csv_report,
                file_name=f"{name}_CareerScope_Report.csv",
                mime="text/csv",
                use_container_width=True
            )


# =========================================================
# ANALYTICS DASHBOARD
# =========================================================

elif page == "📊 Analytics Dashboard":

    st.markdown("""
    <div class="hero">

        <h1>📊 Analytics Dashboard</h1>

        <p>
        Explore career requirements and
        skill landscapes.
        </p>

    </div>
    """, unsafe_allow_html=True)

    career_df = pd.read_csv(
        "data/career_skills.csv"
    )

    # =====================================================
    # KPI CARDS
    # =====================================================

    total_careers = career_df[
        "career"
    ].nunique()

    total_skills = career_df[
        "skill"
    ].nunique()

    total_categories = career_df[
        "category"
    ].nunique()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "🎯 Career Paths",
            total_careers
        )

    with col2:

        st.metric(
            "🛠️ Skills",
            total_skills
        )

    with col3:

        st.metric(
            "📚 Skill Categories",
            total_categories
        )

    st.markdown("---")

    # =====================================================
    # CAREER SELECTION
    # =====================================================

    st.subheader(
        "🎯 Explore a Career"
    )

    selected_career = st.selectbox(
        "Select Career",
        sorted(
            career_df["career"].unique()
        )
    )

    selected_df = career_df[
        career_df["career"] == selected_career
    ].copy()

    # =====================================================
    # REQUIRED SKILLS
    # =====================================================

    st.subheader(
        f"⭐ Required Skills — {selected_career}"
    )

    fig = px.bar(
        selected_df,
        x="skill",
        y="required_level",
        text="required_level",
        range_y=[0, 5],
        title=f"Required Skill Levels for {selected_career}"
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        xaxis_title="Skills",
        yaxis_title="Required Level"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # =====================================================
    # CATEGORY DISTRIBUTION
    # =====================================================

    st.subheader(
        "📚 Skill Category Distribution"
    )

    category_count = (
        selected_df["category"]
        .value_counts()
        .reset_index()
    )

    category_count.columns = [
        "category",
        "count"
    ]

    fig2 = px.pie(
        category_count,
        names="category",
        values="count",
        title=f"Skill Categories — {selected_career}"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.markdown("---")

    # =====================================================
    # SKILL TABLE
    # =====================================================

    st.subheader(
        "📋 Career Skill Requirements"
    )

    st.dataframe(
        selected_df[
            [
                "skill",
                "category",
                "required_level"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.info(
        "💡 Higher required levels indicate skills "
        "that are more important for the selected career."
    )