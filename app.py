import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from etl.business_impact import generate_business_impact
from etl.ai_insights import generate_ai_insights
from etl.validator import validate_data
from etl.cleaner import clean_data
from etl.loader import load_to_mysql
from etl.sql_executor import run_query
from etl.score_engine import calculate_score_breakdown
from database.db import get_connection
import logging
from etl.compare import compare_data

logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# SESSION STATE INIT (IMPORTANT)
if "cleaned_df" not in st.session_state:
    st.session_state["cleaned_df"] = None



def data_profile(df):
    profile = {}

    profile["rows"] = df.shape[0]
    profile["columns"] = df.shape[1]
    profile["column_names"] = list(df.columns)
    profile["data_types"] = df.dtypes.astype(str)

    profile["missing_values"] = df.isnull().sum()
    profile["duplicate_rows"] = df.duplicated().sum()

    return profile




def generate_report(score, issues):
    report = f"""
DATA QUALITY REPORT

Overall Score: {score}/100

Key Issues:
- Invalid Emails: {len(issues['invalid_emails'])}
- Invalid Phones: {len(issues['invalid_phones'])}
- Negative Amounts: {len(issues['negative_amounts'])}

Recommendation:
- Clean invalid records before loading into analytics systems
- Enforce schema validation at ingestion stage
"""
    return report

def get_health_status(score):
    if score >= 80:
        return "🟢 Good"
    elif score >= 50:
        return "🟡 Medium"
    else:
        return "🔴 Bad"
    

st.set_page_config(page_title="SmartETL", layout="wide")

st.title("📊 SmartETL - Data Quality & ETL Platform")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])


if uploaded_file is not None:
    logging.info(f"Uploaded file: {uploaded_file.name} | Size: {uploaded_file.size} bytes")
    engine = get_connection()
    df = pd.read_csv(uploaded_file)
    issues = validate_data(df)

    score_breakdown = calculate_score_breakdown(df, issues)

    st.subheader("📊 Data Quality Score Breakdown")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Completeness", score_breakdown["completeness"])

    with col2:
        st.metric("Validity", score_breakdown["validity"])

    with col3:
        st.metric("Consistency", score_breakdown["consistency"])

    with col4:
        st.metric("Accuracy", score_breakdown["accuracy"])

    st.metric("Overall Score", score_breakdown["overall"])

    st.subheader("🔍 Data Quality Issues Detected")
    st.write("Invalid Emails:", len(issues["invalid_emails"]))
    st.write("Invalid Phones:", len(issues["invalid_phones"]))
    st.write("Negative Amounts:", len(issues["negative_amounts"]))
    st.write("Rows with Missing Values:", len(issues["missing_values"]))
    st.success("File uploaded successfully!")

    st.subheader("📄 Dataset Preview")
    st.dataframe(df.head())

    # PROFILE ENGINE
    profile = data_profile(df)

    st.subheader("📊 Dataset Overview")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Rows:", profile["rows"])
        st.write("Columns:", profile["columns"])
        st.write("Duplicate Rows:", profile["duplicate_rows"])

    with col2:
        st.write("Column Names:")
        st.write(profile["column_names"])

    st.subheader("🧬 Data Types")
    st.write(profile["data_types"])

    st.subheader("⚠️ Missing Values")
    st.write(profile["missing_values"])

        # DATA QUALITY ENGINE
    score = score_breakdown["overall"]
    status = get_health_status(score)
    report = generate_report(score, issues)

    business_insights = generate_business_impact(df, issues, score)
    st.subheader("📊 Business Impact Analysis (NEW)")
    st.text(business_insights)

    st.subheader("🧠 AI Data Quality Report")
    st.text(report)

    st.subheader("🧠 AI Business Insights Engine")

    insights = generate_ai_insights(df, issues, score)

    st.write(insights)

    st.subheader("📊 Data Quality Score")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Quality Score", f"{score}/100")

    with col2:
        st.metric("Health Status", status)

    st.subheader("📈 Analytics Dashboard")

    missing_df = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values
})

    fig_missing = px.bar(
        missing_df,
        x="Column",
        y="Missing Values",
        color="Missing Values",
        title="Missing Values by Column"
    )

    st.plotly_chart(fig_missing, use_container_width=True)
        
    if "Amount" in df.columns:
        fig_amount = px.histogram(
            df,
            x="Amount",
            nbins=20,
            title="Distribution of Amount"
        )

        st.plotly_chart(fig_amount, use_container_width=True)
    
    if "City" in df.columns and "Amount" in df.columns:

        city_sales = (
            df.groupby("City")["Amount"]
            .sum()
            .reset_index()
        )

        fig_city = px.bar(
            city_sales,
            x="City",
            y="Amount",
            color="City",
            title="Revenue by City"
        )

        st.plotly_chart(fig_city, use_container_width=True)

    fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=score,
    title={"text": "Overall Data Quality Score"},
    gauge={
        "axis": {"range": [0, 100]},
        "bar": {"color": "green"},
        "steps": [
            {"range": [0, 50], "color": "#ffcccc"},
            {"range": [50, 80], "color": "#fff3cd"},
            {"range": [80, 100], "color": "#d4edda"}
        ]
    }
))

    st.plotly_chart(fig, use_container_width=True)


    dtype_counts = df.dtypes.astype(str).value_counts()

    fig_dtype = px.pie(
        values=dtype_counts.values,
        names=dtype_counts.index,
        title="Column Data Types"
    )

    st.plotly_chart(fig_dtype, use_container_width=True)



    # CLEANING SECTION
    st.subheader("🧹 Data Cleaning")

    if st.button("Clean Data"):

        cleaned_df = clean_data(df)
        comparison_df = compare_data(df, cleaned_df)
        st.session_state["cleaned_df"] = cleaned_df

        st.success("Data cleaned successfully!")
        logging.info("Data cleaning completed")

        col1, col2 = st.columns(2)

        with col1:
            st.write("📌 Before Cleaning")
            st.dataframe(df.head())

        with col2:
            st.write("✨ After Cleaning")
            st.dataframe(cleaned_df.head())

            st.subheader("🔄 Raw vs Cleaned Comparison")

            st.dataframe(comparison_df)

        csv = cleaned_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Cleaned Data",
            data=csv,
            file_name="cleaned_data.csv",
            mime="text/csv"
        )
    st.subheader("🗄️ Load Data into MySQL")

    if st.button("Load to MySQL"):
        try:
            cleaned_df = st.session_state["cleaned_df"]

            if cleaned_df is None:
                st.error("Please clean data before loading to MySQL")
                st.stop()

            table_name = "cleaned_data"

            load_to_mysql(cleaned_df, table_name, engine)

            st.success(f"Data loaded successfully into MySQL table: {table_name}")

            logging.info(f"Loaded {len(cleaned_df)} rows into MySQL table cleaned_data")

        except Exception as e:
            st.warning("Database not available in cloud. Running in demo mode.")
            st.write("Error:", e)

    st.subheader("🧠 SQL Query Engine")

    if st.session_state["cleaned_df"] is None:
        st.warning("Please clean and load data before running SQL queries")
    else:
        query = st.text_area(
            "Write your SQL query",
            value="SELECT * FROM cleaned_data LIMIT 10"
        )

        if st.button("Run Query"):

            result_df, error = run_query(engine, query)

            if error:
                st.error(error)
            else:
                st.dataframe(result_df)
                logging.info(f"Executed SQL query: {query}")