import streamlit as st
import pandas as pd
from absa_pipeline import analyze_reviews

st.set_page_config(page_title="ABSA Web App", layout="wide")
st.title("Aspect-Based Sentiment Analysis for Mobile App Reviews")

uploaded_file = st.file_uploader("Upload a CSV file with a 'review' column", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("### Uploaded Reviews", df.head())

    if "review" not in df.columns:
        st.error("CSV must contain a column named 'review'")
    else:
        with st.spinner("Analyzing..."):
            result_df = analyze_reviews(df)
            st.success("Analysis Complete!")

            st.write("### Results")
            st.dataframe(result_df)

            st.download_button(
                label="Download Results as CSV",
                data=result_df.to_csv(index=False),
                file_name="absa_results.csv",
                mime="text/csv"
            )
