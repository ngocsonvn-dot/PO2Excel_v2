import streamlit as st
from ui.dashboard import render_dashboard

st.set_page_config(page_title="PO2Excel Professional", layout="wide")

render_dashboard()