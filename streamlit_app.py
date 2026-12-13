import streamlit as st
import pandas as pd

st.set_page_config(page_title="Credit Risk Analysis", layout="wide")
st.title("Credit Risk Analysis")

file = st.file_uploader("Upload your Excel or CSV file", type=["xlsx", "csv"])

if file:
    df = pd.read_csv(file) if file.name.endswith(".csv") else pd.read_excel(file)
    st.subheader("Data preview")
    st.dataframe(df.head(100))

    st.subheader("Summary")
    st.write(df.describe(include="all"))

    cat_cols = df.select_dtypes(include="object").columns.tolist()
    num_cols = df.select_dtypes(include="number").columns.tolist()

    if cat_cols:
        col = st.selectbox("Category column", cat_cols)
        st.bar_chart(df[col].value_counts())
    if num_cols:
        col = st.selectbox("Numeric column", num_cols)
        st.bar_chart(df[col])
else:
    st.info("Upload a file to begin.")
