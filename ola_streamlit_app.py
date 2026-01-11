import streamlit as st
import pandas as pd
import sqlalchemy as sa
from pathlib import Path


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="OLA Ride Insights Dashboard",
    page_icon="logos/ola_logo.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SQL SERVER CONNECTION ----------------
engine = sa.create_engine(
    "mssql+pyodbc://@VIGNESH\\SQLEXPRESS/ola_project"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&Trusted_Connection=yes"
    "&TrustServerCertificate=yes"
)

# ---------------- SQL QUERIES ----------------
QUERIES = {
    "Q1. Successful Bookings": """
        SELECT * FROM dbo.ola_cleaned_data
        WHERE booking_status='Success';
    """,

    "Q2. Avg Ride Distance by Vehicle Type": """
        SELECT vehicle_type, AVG(ride_distance) AS Avg_distance
        FROM dbo.ola_cleaned_data
        GROUP BY vehicle_type;
    """,

    "Q3. Cancelled Rides by Customer": """
        SELECT * FROM dbo.ola_cleaned_data
        WHERE canceled_rides_by_customer != 'nan';
    """,

    "Q4. Top 5 Customers by Ride Count": """
        SELECT TOP 5 customer_id, COUNT(booking_id) AS total_rides
        FROM dbo.ola_cleaned_data
        GROUP BY customer_id
        ORDER BY total_rides DESC;
    """,

    "Q5. Cancelled by Drivers (Personal & Car Issue)": """
        SELECT COUNT(*) AS cancelled_rides_drivers
        FROM dbo.ola_cleaned_data
        WHERE canceled_rides_by_driver='Personal & Car related issue';
    """,

    "Q6. Max & Min Driver Ratings (Prime Sedan)": """
        SELECT MAX(driver_ratings) AS max_rating,
               MIN(driver_ratings) AS min_rating
        FROM dbo.ola_cleaned_data
        WHERE vehicle_type='Prime Sedan';
    """,

    "Q7. UPI Payments": """
        SELECT * FROM dbo.ola_cleaned_data
        WHERE payment_method='UPI';
    """,

    "Q8. Avg Customer Rating by Vehicle Type": """
        SELECT vehicle_type, AVG(customer_rating) AS avg_customer_rating
        FROM dbo.ola_cleaned_data
        GROUP BY vehicle_type;
    """,

    "Q9. Total Booking Value (Successful Rides)": """
        SELECT SUM(booking_value) AS total_booking_value
        FROM dbo.ola_cleaned_data
        WHERE booking_status='Success';
    """,

    "Q10. Incomplete Rides with Reason": """
        SELECT booking_id, incomplete_rides_reason
        FROM dbo.ola_cleaned_data
        WHERE incomplete_rides=1;
    """
}

# ---------------- TITLE ----------------
st.markdown(
    "<h1 style='text-align:center;'> OLA Ride Insights Dashboard</h1>",
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("## 🧭 Navigation")
page = st.sidebar.selectbox(
    "Choose a page:",
    ["Home","SQL Analysis", "Power BI Dashboard","Files"]
)
# ================= HOME PAGE =================
if page == "Home":
    st.markdown("## 🏠 Home")

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("### 📌 Project Overview")
        st.write(
            """
            This project analyzes **OLA ride booking data** using:
            - **SQL Server** for querying and analysis
            - **Python (Pandas)** for EDA
            - **Power BI** for interactive dashboards
            - **Streamlit** for application integration
            """
        )

        st.markdown("### 🎯 Key Highlights")
        st.markdown(
            """
            - Total Bookings: **103,024**
            - Total Booking Value: **₹35M**
            - Peak Hours: **6 PM – 9 PM**
            - Success Rate: **62.09%**
            """
        )

    with col2:
        st.markdown("### 🛠️ Technologies Used")
        st.markdown(
            """
            - SQL Server  
            - Python (Pandas, NumPy)  
            - Power BI  
            - Streamlit  
            """
        )

        st.markdown("### 📊 What You Can Explore")
        st.markdown(
            """
            - Run SQL queries and view results  
            - Explore live Power BI dashboards  
            - Download datasets, EDA notebooks, SQL scripts, and PBIX files  
            """
        )

elif page == "Files":
    st.markdown("## 📁 Project Resources")

        # ---------------- SIDEBAR: DATA  ----------------
    st.markdown("### 📂 Dataset ")

    DATASET_PATH = Path("files/ola_cleaned_data.xlsx")

    # -------- Download Excel Dataset --------
    if DATASET_PATH.exists():
        with open(DATASET_PATH, "rb") as f:
            st.download_button(
                label="📥 Download Excel Dataset",
                data=f,
                file_name="ola_cleaned_data.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    EDA_PATH = Path("files/OLA_EDA.ipynb")
    st.markdown("### 📈 EDA Analysis")
    # -------- Download EDA Notebook --------
    if EDA_PATH.exists():
        with open(EDA_PATH, "rb") as f:
            st.download_button(
                label="📥 Download EDA Notebook (ipynb)",
                data=f,
                file_name="OLA_EDA.ipynb",
                mime="application/x-ipynb+json"
            )

    # -------- Download EDA Notebook --------
    st.markdown("### 🗄️ SQL Files")

    SQL_FILE_PATH = Path("files/ola_queries.sql")


    # ---------- Download SQL file ----------
    if SQL_FILE_PATH.exists():
        with open(SQL_FILE_PATH, "rb") as f:
            st.download_button(
                "📥 Download SQL File",
                f,
                file_name="ola_queries.sql",
                mime="text/sql"
            )

    # -------- Download Power BI --------

    PBIX_PATH = Path("files/OLA_Dashboard.pbix")

    st.markdown("### 📊 Power BI File")

    if PBIX_PATH.exists():
        with open(PBIX_PATH, "rb") as f:
            st.download_button(
                label="📥 Download Power BI (.pbix)",
                data=f,
                file_name="OLA_Dashboard.pbix",
                mime="application/octet-stream"
            )
    else:
        st.error("Power BI file not found")

# ================= SQL ANALYSIS PAGE =================
if page == "SQL Analysis":
    st.markdown("## 📄 SQL Query Analysis")

    col1, col2 = st.columns([1, 3])

    with col1:
        st.markdown("### 🔍 Select Query")
        selected_query = st.selectbox(
            "",
            list(QUERIES.keys()),
            label_visibility="collapsed"
        )
        run_btn = st.button("Run Query 🚀", use_container_width=True)

    with col2:
        if run_btn:
            df = pd.read_sql(QUERIES[selected_query], engine)

            if df.shape == (1, 1):
                value = df.iloc[0, 0]
                if value is None:
                    value = 0
                st.metric(selected_query, round(value, 2))
            else:
                st.dataframe(df, use_container_width=True)

# ================= POWER BI DASHBOARD PAGE =================
elif page == "Power BI Dashboard":
    st.markdown("## 📊 Power BI Dashboard")

    st.components.v1.iframe(
        src="https://app.powerbi.com/view?r=eyJrIjoiMmI1MmU0NmYtNzkwMC00OTc3LTlmOTYtNTI4YTQyYTY3YmRiIiwidCI6ImJiNzUyZDk4LTdkMjYtNDcxNy1iM2I5LTFkNWZjMWNhZWMzYSJ9",
        width=1500,
        height=650,
        scrolling=True
    )

# ---------------- FOOTER ----------------
st.markdown(
    """
    <div style="text-align:center; padding:12px; font-size:14px; color:#777;">
        Built using Streamlit, SQL Server & Power BI<br>
        OLA Ride Insights Project
    </div>
    """,
    unsafe_allow_html=True
)
