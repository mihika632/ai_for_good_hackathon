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

## 🗂️ Dataset Schema (Sample)

```sql
JOB_LISTINGS (
  JOB_ID STRING,
  JOB_TITLE STRING,
  DEPARTMENT STRING,
  LOCATION STRING,
  SALARY NUMBER,
  POSTED_DATE DATE,
  LAST_UPDATED TIMESTAMP
)
