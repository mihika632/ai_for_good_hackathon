# 🚀 AI-Powered Data Quality Monitor for Common Data Jobs  
### Snowflake Native App | AI for Good Hackathon

---

## 🌍 Problem Statement

Public-sector job portals and enterprise hiring systems rely on large volumes of job data.  
However, these datasets often suffer from:

- Missing critical fields (salary, job title)
- Duplicate or outdated job postings
- Invalid or inconsistent values
- Poor explainability for non-technical stakeholders

This leads to **low trust, biased insights, and inefficient hiring decisions**.

---

## 💡 Solution Overview

This project presents an **AI-powered Data Quality Monitor** built as a **Snowflake Native App** that:

- Automatically evaluates job data quality
- Runs entirely inside Snowflake (no data movement)
- Uses AI and rule-based logic to explain issues in plain language
- Helps governments and enterprises take informed action

> *From raw data metrics to actionable insights.*

---

## 🤖 AI-for-Good Impact

- Improves trust in public employment data
- Enables fair and transparent hiring
- Reduces misinformation from stale or incomplete listings
- Makes data insights accessible to non-technical users

---

## 🧱 Tech Stack

| Layer | Technology |
|-----|-----------|
| Data Platform | Snowflake |
| Processing | Snowpark (SQL) |
| UI | Streamlit in Snowflake |
| AI Explainability | Snowflake Cortex (with rule-based fallback) |
| Deployment | Snowflake Native App |

---


### 🚀 Running the Application (Inside Snowflake)

1. Log in to **Snowflake UI**
2. Create a database and schema (if not already present)
3. Run the SQL script from `sql/sample_data.sql` in a Snowflake Worksheet
4. Navigate to **Streamlit → Create App**
5. Paste the code from `streamlit_app/app.py`
6. Select the appropriate:
   - Warehouse  
   - Database  
   - Schema
7. Click **Run**

The application will execute securely inside Snowflake.

---

### 🧠 About AI Explainability

The application is **Cortex-ready** and attempts to generate AI-based explanations using Snowflake Cortex.

If AI inference is unavailable due to regional constraints, the system **automatically falls back to rule-based natural language insights**, ensuring uninterrupted functionality and explainability.

No configuration changes are required to switch between modes.

---

