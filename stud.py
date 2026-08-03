import streamlit as st
import pandas as pd

st.title("Student Marks Dashboard")

df = pd.read_csv("marks.csv")

st.subheader("Student Marks")
st.dataframe(df)

st.subheader("Marks Distribution")
st.bar_chart(df.set_index("student"))