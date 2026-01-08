import streamlit as st
import pandas as pd
import plotly.express as px

# ===============================
# LOAD DATA
# ===============================
st.title("Customer Analytics Dashboard")

df = pd.read_csv("customers.csv")

# ===============================
# SIDEBAR FILTER
# ===============================
st.sidebar.header("Filter Data")

departments = st.sidebar.multiselect(
    "Pilih Department",
    options=df["Department"].dropna().unique(),
    default=df["Department"].dropna().unique()
)

genders = st.sidebar.multiselect(
    "Pilih Gender",
    options=df["Gender"].dropna().unique(),
    default=df["Gender"].dropna().unique()
)

min_age, max_age = int(df["Age"].min()), int(df["Age"].max())
age_range = st.sidebar.slider(
    "Rentang Usia",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)

# ===============================
# FILTER DATA
# ===============================
df_filtered = df[
    (df["Department"].isin(departments)) &
    (df["Gender"].isin(genders)) &
    (df["Age"].between(age_range[0], age_range[1]))
]

# ===============================
# KPI METRICS
# ===============================
st.subheader("Ringkasan Data")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customer", len(df_filtered))
col2.metric("Rata-rata Usia", round(df_filtered["Age"].mean(), 1))
col3.metric("Rata-rata Gaji", f"{df_filtered['AnnualSalary'].mean():,.0f}")

# ===============================
# DATA TABLE
# ===============================
st.subheader("Data Tabel")
st.dataframe(df_filtered, use_container_width=True)

# ===============================
# VISUALISASI UTAMA
# ===============================
st.subheader("Visualisasi Statistik Utama")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Distribusi Gender")
    pie_gender = px.pie(
        df_filtered,
        names="Gender",
        hole=0.4
    )
    st.plotly_chart(pie_gender, use_container_width=True)

with col2:
    st.subheader("Gaji Rata-rata per Department")
    salary_dept = (
        df_filtered
        .groupby("Department", as_index=False)["AnnualSalary"]
        .mean()
    )

    bar_salary = px.bar(
        salary_dept,
        x="Department",
        y="AnnualSalary",
        text_auto=".2s"
    )
    st.plotly_chart(bar_salary, use_container_width=True)

# ===============================
# CHART TAMBAHAN 1
# ===============================
st.subheader("Distribusi Usia Customer")

hist_age = px.histogram(
    df_filtered,
    x="Age",
    nbins=10
)
st.plotly_chart(hist_age, use_container_width=True)

# ===============================
# CHART TAMBAHAN 2
# ===============================
st.subheader("Distribusi Gaji Berdasarkan Gender")

box_salary_gender = px.box(
    df_filtered,
    x="Gender",
    y="AnnualSalary"
)
st.plotly_chart(box_salary_gender, use_container_width=True)

# ===============================
# CATATAN
# ===============================
st.info(
    "Dashboard ini menampilkan analisis customer berdasarkan "
    "Department, Gender, Usia, dan AnnualSalary dari file customers.csv."
)
