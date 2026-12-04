import streamlit as st
import plotly.express as px

st.title("BlueFin Robo Advisor")

st.success("Plotly installed successfully!")

fig = px.pie(
    names=["Cash", "Bonds", "Shares"],
    values=[20, 40, 40],
    title="Sample Portfolio"
)

st.plotly_chart(fig)
