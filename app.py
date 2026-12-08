import pandas as pd
import streamlit as st

TOTAL_ROWS, TOTAL_LAUNDERING = 1_345_565, 1_495      # test set size, from the notebook

st.title("AML Alert Prioritization Engine")
st.caption("Synthetic IBM AML data. Test window 8-10 Sept 2022.")

alerts = pd.read_csv("alerts_top10pct.csv")
budget = st.slider("Review budget (% of transactions)", 0.1, 10.0, 1.0, 0.1)
k = int(TOTAL_ROWS * budget / 100)
top = alerts.head(k)
caught = int(top["is_laundering"].sum())

col1, col2, col3 = st.columns(3)
col1.metric("Transactions reviewed", f"{k:,}")
col2.metric("Laundering caught", f"{caught:,} of {TOTAL_LAUNDERING:,}")
col3.metric("Recall", f"{caught / TOTAL_LAUNDERING:.1%}")

st.dataframe(top.head(500))
st.image("shap_importance.png")
