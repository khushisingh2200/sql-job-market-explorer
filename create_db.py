import pandas as pd
import sqlite3

# ── Step 1: Load cleaned CSV ──
df = pd.read_csv("data/jobs_cleaned.csv")
print("Loaded:", df.shape)

# ── Step 2: Connect to database ──
# This creates jobs.db automatically if it doesn't exist
conn = sqlite3.connect("jobs.db")
print("Database connected")

# ── Step 3: Load dataframe into database as a table ──
df.to_sql("jobs", conn, if_exists="replace", index=False)
print("Table 'jobs' created successfully")

# ── Step 4: Verify it worked ──
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM jobs")
count = cursor.fetchone()[0]
print(f"Total rows in database: {count}")

# ── Step 5: Preview column names from database ──
cursor.execute("PRAGMA table_info(jobs)")
columns = cursor.fetchall()
print("\nColumns in database:")
for col in columns:
    print(f"  {col[1]} — {col[2]}")

conn.close()
print("\nDatabase closed successfully")