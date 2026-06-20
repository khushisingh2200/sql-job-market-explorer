# SQL-Powered Job Market Explorer

A relational SQLite database with 11 analytical SQL queries and an interactive Streamlit dashboard for exploring Data Analyst job market trends. Includes a Google Looker Studio BI dashboard for business reporting.

---

## What This Project Does

1. Loads cleaned job postings data into a SQLite relational database
2. Runs 11 business SQL queries to extract hiring insights
3. Presents results in an interactive Streamlit dashboard
4. Includes a live custom SQL input box for real-time querying
5. Exports insights to Google Looker Studio for BI reporting

---

## Key Insight

> Junior DA roles demand SQL in 63% of postings vs Python in 22% — used to prioritise personal learning roadmap

---

## Project Structure

    sql-job-market-explorer/
    ├── data/
    │   └── jobs_cleaned.csv
    ├── create_db.py
    ├── queries.py
    ├── app.py
    ├── requirements.txt
    └── README.md

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| SQLite | Relational database |
| pandas | Data loading and processing |
| Streamlit | Interactive dashboard |
| Plotly | Charts and visualisations |
| Google Looker Studio | BI dashboard |

---

## SQL Concepts Demonstrated

- GROUP BY and COUNT for aggregation
- UNION ALL for combining skill queries
- CASE WHEN for conditional aggregation
- HAVING for filtering grouped results
- Subqueries for percentage calculations

---

## How to Run

**Step 1 — Install dependencies:**
```bash
pip install -r requirements.txt
```

**Step 2 — Create the database:**
```bash
python create_db.py
```

**Step 3 — Run queries:**
```bash
python queries.py
```

**Step 4 — Launch dashboard:**
```bash
streamlit run app.py
```

---

## Dashboard Features

- 9 prebuilt analytical queries selectable from sidebar
- Interactive bar and pie charts for each query
- Raw results table alongside every chart
- Live custom SQL input box — write and run any query in real time
- 3 KPI metrics — total jobs, companies, cities

## ## Live BI Dashboard

View the interactive Looker Studio dashboard here:
[Job Market BI Dashboard](https://datastudio.google.com/reporting/602eef30-1403-4363-a4dc-4971282c5e38)

## Dashboard Preview
[Looker Studio Dashboard](img.png)