import streamlit as st
import pandas as pd

st.title("📉 Sell Candidate Finder")

st.write("Find stocks that may be good sell candidates.")

uploaded_file = st.file_uploader(
    "Upload sell_candidates.csv",
    type="csv"
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.write("Top Sell Candidates")

    st.dataframe(
        df.sort_values(
            "sell_score",
            ascending=False
        ).head(20)
    )
