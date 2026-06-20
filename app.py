import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# ── Setup ──
st.set_page_config(page_title="SQL Job Market Explorer", layout="wide")
st.title("🔍 SQL Job Market Explorer")
st.markdown("Explore 1,750+ Data Analyst job postings using SQL queries")

# ── Connect ──
conn = sqlite3.connect("jobs.db")

# ── Predefined queries ──
QUERIES = {
    "Jobs by Seniority Level": {
        "sql": """
            SELECT seniority, COUNT(*) as total_jobs
            FROM jobs
            WHERE seniority IS NOT NULL
            GROUP BY seniority
            ORDER BY total_jobs DESC
        """,
        "chart": "bar",
        "x": "seniority",
        "y": "total_jobs"
    },
    "Top 10 Companies Hiring": {
        "sql": """
            SELECT company, COUNT(*) as total_jobs
            FROM jobs
            GROUP BY company
            ORDER BY total_jobs DESC
            LIMIT 10
        """,
        "chart": "bar",
        "x": "company",
        "y": "total_jobs"
    },
    "Work Type Distribution": {
        "sql": """
            SELECT onsite_remote,
                   COUNT(*) as total_jobs,
                   ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as percentage
            FROM jobs
            GROUP BY onsite_remote
            ORDER BY total_jobs DESC
        """,
        "chart": "pie",
        "x": "onsite_remote",
        "y": "total_jobs"
    },
    "Most In-Demand Skills": {
        "sql": """
            SELECT 'Python' as skill, SUM(Python) as mentions FROM jobs UNION ALL
            SELECT 'SQL', SUM(SQL) FROM jobs UNION ALL
            SELECT 'Excel', SUM(Excel) FROM jobs UNION ALL
            SELECT 'Tableau', SUM(Tableau) FROM jobs UNION ALL
            SELECT 'Power BI', SUM([Power BI]) FROM jobs UNION ALL
            SELECT 'R', SUM(R) FROM jobs UNION ALL
            SELECT 'Machine Learning', SUM([Machine Learning]) FROM jobs UNION ALL
            SELECT 'AWS', SUM(AWS) FROM jobs UNION ALL
            SELECT 'Azure', SUM(Azure) FROM jobs
            ORDER BY mentions DESC
        """,
        "chart": "bar",
        "x": "skill",
        "y": "mentions"
    },
    "Top 10 Cities Hiring": {
        "sql": """
            SELECT city, state, COUNT(*) as total_jobs
            FROM jobs
            WHERE city IS NOT NULL
            GROUP BY city, state
            ORDER BY total_jobs DESC
            LIMIT 10
        """,
        "chart": "bar",
        "x": "city",
        "y": "total_jobs"
    },
    "Employment Type Breakdown": {
        "sql": """
            SELECT employment_type,
                   COUNT(*) as total_jobs,
                   ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as percentage
            FROM jobs
            WHERE employment_type IS NOT NULL
            GROUP BY employment_type
            ORDER BY total_jobs DESC
        """,
        "chart": "pie",
        "x": "employment_type",
        "y": "total_jobs"
    },
    "Python vs SQL by Seniority": {
        "sql": """
            SELECT seniority,
                   SUM(Python) as python_jobs,
                   SUM(SQL) as sql_jobs,
                   COUNT(*) as total_jobs
            FROM jobs
            WHERE seniority IS NOT NULL
            GROUP BY seniority
            ORDER BY total_jobs DESC
        """,
        "chart": "bar",
        "x": "seniority",
        "y": "total_jobs"
    },
    "Seniority Bands": {
        "sql": """
            SELECT
                CASE
                    WHEN seniority IN ('Entry level', 'Not Applicable') THEN 'Junior'
                    WHEN seniority IN ('Associate', 'Mid-Senior level') THEN 'Mid Level'
                    WHEN seniority = 'Executive' THEN 'Senior'
                    ELSE 'Unknown'
                END as level_band,
                COUNT(*) as total_jobs,
                SUM(Python) as needs_python,
                SUM(SQL) as needs_sql
            FROM jobs
            GROUP BY level_band
            ORDER BY total_jobs DESC
        """,
        "chart": "bar",
        "x": "level_band",
        "y": "total_jobs"
    },
    "Jobs Needing Python AND SQL": {
        "sql": """
            SELECT seniority,
                   COUNT(*) as jobs_needing_both
            FROM jobs
            WHERE Python = 1 AND SQL = 1
            AND seniority IS NOT NULL
            GROUP BY seniority
            ORDER BY jobs_needing_both DESC
        """,
        "chart": "bar",
        "x": "seniority",
        "y": "jobs_needing_both"
    }
}

# ── Sidebar ──
st.sidebar.header("Choose a Query")
selected_query = st.sidebar.selectbox("Select Analysis", list(QUERIES.keys()))

# ── KPI row ──
st.markdown("---")
col1, col2, col3 = st.columns(3)
col1.metric("Total Jobs",    pd.read_sql_query("SELECT COUNT(*) as c FROM jobs", conn)["c"][0])
col2.metric("Companies",     pd.read_sql_query("SELECT COUNT(DISTINCT company) as c FROM jobs", conn)["c"][0])
col3.metric("Cities",        pd.read_sql_query("SELECT COUNT(DISTINCT city) as c FROM jobs", conn)["c"][0])
st.markdown("---")

# ── Run selected query ──
query_config = QUERIES[selected_query]
df = pd.read_sql_query(query_config["sql"], conn)

col_left, col_right = st.columns(2)

# ── Show chart ──
with col_left:
    st.subheader(selected_query)
    if query_config["chart"] == "bar":
        fig = px.bar(df,
                     x=query_config["x"],
                     y=query_config["y"],
                     color=query_config["y"],
                     color_continuous_scale="Blues")
        fig.update_layout(xaxis_tickangle=-30)
        st.plotly_chart(fig, use_container_width=True)
    elif query_config["chart"] == "pie":
        fig = px.pie(df,
                     names=query_config["x"],
                     values=query_config["y"],
                     color_discrete_sequence=px.colors.sequential.Blues_r)
        st.plotly_chart(fig, use_container_width=True)

# ── Show table ──
with col_right:
    st.subheader("Raw Results")
    st.dataframe(df, use_container_width=True)
    st.caption(f"{len(df)} rows returned")

# ── Custom SQL box ──
st.markdown("---")
st.subheader("✍️ Write Your Own SQL Query")
custom_sql = st.text_area("Type any SQL query here:",
                           value="SELECT title, company, city, seniority FROM jobs LIMIT 10",
                           height=100)

if st.button("Run Query"):
    try:
        custom_df = pd.read_sql_query(custom_sql, conn)
        st.success(f"Query returned {len(custom_df)} rows")
        st.dataframe(custom_df, use_container_width=True)
    except Exception as e:
        st.error(f"SQL Error: {e}")

conn.close()