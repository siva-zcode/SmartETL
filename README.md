# SmartETL - AI Powered Data Quality, ETL & Analytics Platform

---

## Overview

SmartETL is an end-to-end **data engineering project** that simulates an enterprise-grade ETL and analytics platform.  

It enables users to:
- Upload raw datasets  
- Perform automated profiling  
- Validate and clean data  
- Compare raw vs cleaned datasets  
- Generate data quality scores  
- Get AI-powered insights  
- Load data into MySQL  
- Run SQL queries  
- Visualize analytics dashboards  

This project demonstrates real-world **ETL workflows used in data engineering and analytics teams**.

---

## Key Features

---

### 1. Data Upload Module

- Upload CSV files via Streamlit interface  
- Instant dataset preview  
- Handles messy real-world datasets  

---

### 2. Data Profiling Engine

Automatically analyzes dataset:

- Row count  
- Column count  
- Column names  
- Data types detection  
- Missing value analysis  
- Duplicate row detection  

---

### 3. Rule-Based Data Validation Engine

A configurable validation system that checks:

- Email format validation (regex-based)  
- Phone number validation (10-digit rule)  
- Negative value detection  
- Missing value detection  
- Row-level issue tracking  

Rules are managed centrally via configuration file.

---

### 4. Data Cleaning Engine

Automated cleaning pipeline:

- Remove duplicate records  
- Handle missing values  
- Fix invalid formats  
- Standardize text fields  
- Safe type conversions  

---

### 5. Raw vs Cleaned Data Comparison

Provides side-by-side comparison of:

- Original dataset  
- Cleaned dataset  
- Changes applied during transformation  

Highlights real ETL transformation impact.

---

### 6. Data Quality Scoring Engine

Weighted scoring system based on:

- Missing values penalty  
- Duplicate records penalty  
- Invalid numeric values penalty  

Outputs:

- **Data Quality Score (0–100)**  
- **Health Status (Good / Medium / Bad)**  

---

### 7. AI-Powered Data Quality Insights

Automatically generates insights:

- Summary of data quality issues  
- Percentage of invalid records  
- Business recommendations  

---

### 8. MySQL Data Warehouse Integration

- Loads cleaned data into MySQL  
- SQLAlchemy-based database connection  
- Persistent storage for analytics  

---

### 9. SQL Query Engine

Interactive SQL execution system:

- Run SQL queries on processed data  
- View query results in real time  
- Download results as CSV  

---

### 10. Interactive Analytics Dashboard (Plotly)

Visual analytics includes:

- Data distribution charts  
- Missing value analysis  
- Data quality breakdown  
- Column-level insights  

---

### 11. Business Impact Layer

Converts technical issues into business insights:

- Identifies operational risks  
- Highlights data quality issues  
- Provides business-friendly interpretation  

---

### 12. Modular ETL Architecture
etl/
├── validator.py
├── cleaner.py
├── loader.py
├── sql_executor.py
├── compare.py
├── score_engine.py
├── business_impact.py
├── ai_insights.py



---

### 13. End-to-End ETL Workflow


Data Upload
→ Data Profiling
→ Validation Engine
→ Data Cleaning
→ Raw vs Cleaned Comparison
→ Data Quality Scoring
→ AI Insights Generation
→ Load into MySQL
→ SQL Query Execution
→ Dashboard Visualization



---

## Tech Stack

- Python  
- Streamlit  
- Pandas  
- SQLAlchemy  
- PyMySQL  
- Plotly  
- MySQL  

---

## How to Run Locally

```bash
git clone https://github.com/yourusername/SmartETL.git
cd SmartETL

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

streamlit run app.py

Use Case:

SmartETL is designed for organizations dealing with messy datasets containing:

Missing values
Invalid records
Duplicate entries
Inconsistent formats

It automates the full ETL pipeline from ingestion to analytics-ready data.