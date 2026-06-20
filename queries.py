import sqlite3
import pandas as pd

# ── Connect ──
conn = sqlite3.connect("jobs.db")

def run_query(title, query):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")
    df = pd.read_sql_query(query, conn)
    print(df.to_string(index=False))
    return df

# ── Query 1: How many jobs per seniority level? ──
run_query("Jobs by Seniority Level","""
    SELECT seniority, 
           COUNT(*) as total_jobs
    FROM jobs
    WHERE seniority IS NOT NULL
    GROUP BY seniority
    ORDER BY total_jobs DESC
""")

# ── Query 2: Top 10 companies hiring ──
run_query("Top 10 Companies Hiring", """
    SELECT company,
           COUNT(*) as total_jobs
    FROM jobs
    GROUP BY company
    ORDER BY total_jobs DESC
    LIMIT 10
""")

# ── Query 3: Remote vs Onsite vs Hybrid ──
run_query("Work Type Distribution", """
    SELECT onsite_remote,
           COUNT(*) as total_jobs,
           ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as percentage
    FROM jobs
    GROUP BY onsite_remote
    ORDER BY total_jobs DESC
""")

# ── Query 4: Most in-demand skills ──
run_query("Most In-Demand Skills", """
    SELECT 'Python'           as skill, SUM(Python)           as mentions FROM jobs UNION ALL
    SELECT 'SQL'              as skill, SUM(SQL)              as mentions FROM jobs UNION ALL
    SELECT 'Excel'            as skill, SUM(Excel)            as mentions FROM jobs UNION ALL
    SELECT 'Tableau'          as skill, SUM(Tableau)          as mentions FROM jobs UNION ALL
    SELECT 'Power BI'         as skill, SUM([Power BI])       as mentions FROM jobs UNION ALL
    SELECT 'R'                as skill, SUM(R)                as mentions FROM jobs UNION ALL
    SELECT 'Machine Learning' as skill, SUM([Machine Learning]) as mentions FROM jobs UNION ALL
    SELECT 'AWS'              as skill, SUM(AWS)              as mentions FROM jobs UNION ALL
    SELECT 'Azure'            as skill, SUM(Azure)            as mentions FROM jobs
    ORDER BY mentions DESC
""")

# ── Query 5: Top cities hiring ──
run_query("Top 10 Cities Hiring", """
    SELECT city,
           state,
           COUNT(*) as total_jobs
    FROM jobs
    WHERE city IS NOT NULL
    GROUP BY city, state
    ORDER BY total_jobs DESC
    LIMIT 10
""")

# ── Query 6: Full-time vs other employment types ──
run_query("Employment Type Breakdown", """
    SELECT employment_type,
           COUNT(*) as total_jobs,
           ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs), 1) as percentage
    FROM jobs
    WHERE employment_type IS NOT NULL
    GROUP BY employment_type
    ORDER BY total_jobs DESC
""")

# ── Query 7: Companies hiring for remote roles only ──
run_query("Top Companies Offering Remote Work", """
    SELECT company,
           COUNT(*) as remote_jobs
    FROM jobs
    WHERE onsite_remote = 'remote'
    GROUP BY company
    ORDER BY remote_jobs DESC
    LIMIT 10
""")

# ── Query 8: Skills demanded by seniority ──
run_query("Python vs SQL Demand by Seniority", """
    SELECT seniority,
           SUM(Python) as python_jobs,
           SUM(SQL)    as sql_jobs,
           COUNT(*)    as total_jobs
    FROM jobs
    WHERE seniority IS NOT NULL
    GROUP BY seniority
    ORDER BY total_jobs DESC
""")

# ── Query 9: CASE statement — categorise seniority into bands ──
run_query("Seniority Bands", """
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
""")

# ── Query 10: Companies hiring across multiple work types ──
run_query("Companies Hiring Both Remote and Onsite", """
    SELECT company,
           SUM(CASE WHEN onsite_remote = 'remote' THEN 1 ELSE 0 END) as remote_jobs,
           SUM(CASE WHEN onsite_remote = 'onsite' THEN 1 ELSE 0 END) as onsite_jobs,
           SUM(CASE WHEN onsite_remote = 'hybrid' THEN 1 ELSE 0 END) as hybrid_jobs,
           COUNT(*) as total_jobs
    FROM jobs
    GROUP BY company
    HAVING remote_jobs > 0 AND onsite_jobs > 0
    ORDER BY total_jobs DESC
    LIMIT 10
""")

# ── Query 11: Skills combination analysis ──
run_query("Jobs requiring both Python AND SQL", """
    SELECT seniority,
           COUNT(*) as jobs_needing_both
    FROM jobs
    WHERE Python = 1 AND SQL = 1
    GROUP BY seniority
    ORDER BY jobs_needing_both DESC
""")

conn.close()
print("\nAll queries complete")