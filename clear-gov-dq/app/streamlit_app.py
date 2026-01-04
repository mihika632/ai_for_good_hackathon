

import streamlit as st
from snowflake.snowpark import Session
import pandas as pd

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="AI Data Quality Monitor – Job Data",
    layout="wide"
)

st.title("🏛️ AI-Powered Data Quality Monitor for Job Listings")
st.caption("Snowflake Native App | Snowpark | Streamlit | Rule-Based AI")

# ---------------------------------------------------
# SNOWFLAKE SESSION
# ---------------------------------------------------
@st.cache_resource
def get_session():
    return Session.builder.getOrCreate()

session = get_session()

# ---------------------------------------------------
# SIDEBAR CONTROLS
# ---------------------------------------------------
st.sidebar.header("⚙️ Configuration")

table_name = st.sidebar.text_input("Job Listings Table", "JOB_LISTINGS")
stale_days = st.sidebar.slider("Stale Threshold (days)", 30, 365, 180)
run_checks = st.sidebar.button("▶ Run Data Quality Analysis")

# ---------------------------------------------------
# MAIN LOGIC
# ---------------------------------------------------
if run_checks:
    try:
        # -------------------------------
        # BASIC METRICS
        # -------------------------------
        total = session.sql(f"SELECT COUNT(*) FROM {table_name}").collect()[0][0]

        dup = session.sql(f"""
            SELECT COUNT(*) FROM (
                SELECT JOB_TITLE FROM {table_name}
                GROUP BY JOB_TITLE HAVING COUNT(*) > 1
            )
        """).collect()[0][0]

        invalid_salary = session.sql(f"""
            SELECT COUNT(*) FROM {table_name}
            WHERE SALARY IS NULL OR SALARY < 0
        """).collect()[0][0]

        stale = session.sql(f"""
            SELECT COUNT(*) FROM {table_name}
            WHERE POSTED_DATE < DATEADD(day, -{stale_days}, CURRENT_DATE())
        """).collect()[0][0]

        # -------------------------------
        # NULL ANALYSIS
        # -------------------------------
        null_df = session.sql(f"""
            SELECT
                SUM(IFF(JOB_TITLE IS NULL, 1, 0)) AS JOB_TITLE,
                SUM(IFF(DEPARTMENT IS NULL, 1, 0)) AS DEPARTMENT,
                SUM(IFF(LOCATION IS NULL, 1, 0)) AS LOCATION,
                SUM(IFF(SALARY IS NULL, 1, 0)) AS SALARY,
                SUM(IFF(POSTED_DATE IS NULL, 1, 0)) AS POSTED_DATE
            FROM {table_name}
        """).to_pandas()

        total_nulls = int(null_df.sum(axis=1))

        # -------------------------------
        # DATA QUALITY SCORE
        # -------------------------------
        issue_ratio = (dup + invalid_salary + stale + total_nulls) / max(total, 1)
        quality_score = max(0, int(100 - issue_ratio * 100))

        # -------------------------------
        # RISK LEVEL
        # -------------------------------
        if quality_score >= 85:
            risk = "🟢 Low Risk"
        elif quality_score >= 65:
            risk = "🟡 Medium Risk"
        else:
            risk = "🔴 High Risk"

        # ---------------------------------------------------
        # DASHBOARD METRICS
        # ---------------------------------------------------
        st.subheader("📊 Dataset Health Overview")

        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Total Records", total)
        c2.metric("Quality Score", f"{quality_score}/100")
        c3.metric("Risk Level", risk)
        c4.metric("Duplicate Jobs", dup)
        c5.metric("Stale Jobs", stale)

        # ---------------------------------------------------
        # ISSUE BREAKDOWN
        # ---------------------------------------------------
        st.subheader("🧪 Issue Breakdown")

        breakdown_df = pd.DataFrame({
            "Issue Type": [
                "Duplicate Jobs",
                "Invalid Salary",
                "Stale Jobs",
                "Missing Fields"
            ],
            "Count": [
                dup,
                invalid_salary,
                stale,
                total_nulls
            ]
        })

        st.dataframe(breakdown_df, use_container_width=True)

        # ---------------------------------------------------
        # DEPARTMENT-WISE QUALITY
        # ---------------------------------------------------
        st.subheader("🏢 Department-wise Data Quality")

        dept_df = session.sql(f"""
            SELECT
                DEPARTMENT,
                COUNT(*) AS TOTAL,
                SUM(IFF(SALARY IS NULL OR SALARY < 0, 1, 0)) AS SALARY_ISSUES,
                SUM(IFF(POSTED_DATE < DATEADD(day, -{stale_days}, CURRENT_DATE()), 1, 0)) AS STALE_JOBS
            FROM {table_name}
            GROUP BY DEPARTMENT
            ORDER BY SALARY_ISSUES DESC
        """).to_pandas()

        st.dataframe(dept_df, use_container_width=True)

        # ---------------------------------------------------
        # RULE-BASED AI INSIGHTS (CORE)
        # ---------------------------------------------------
        st.subheader("🤖 Intelligent Insights (Rule-Based AI)")

        insights = []

        if dup > 0:
            insights.append("High number of duplicate job titles detected, which can confuse applicants.")
        if invalid_salary > 0:
            insights.append("Missing or invalid salary information may reduce applicant trust.")
        if stale > 0:
            insights.append("Outdated job postings indicate lack of regular data refresh.")
        if total_nulls > 0:
            insights.append("Critical fields have missing values, impacting data reliability.")

        if not insights:
            insights.append("The dataset shows strong data quality with minimal issues detected.")

        for i in insights:
            st.info(i)

        # ---------------------------------------------------
        # ACTIONABLE RECOMMENDATIONS
        # ---------------------------------------------------
        st.subheader("📌 Recommended Actions")

        st.markdown("""
        - Enforce validation rules at data ingestion
        - Schedule periodic freshness checks
        - Assign ownership for department-level data quality
        - Automate cleanup of expired job postings
        """)

    except Exception as e:
        st.error("Failed to analyze data")
        st.code(str(e))

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
st.divider()
st.caption("Production-ready rule-based intelligence | Snowflake Native App")
