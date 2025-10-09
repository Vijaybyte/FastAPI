import streamlit as st
from query_tab import render_query_tab
from admin_tab import render_admin_tab

# --- Page Configuration ---
st.set_page_config(
    page_title="Greeter App",
    page_icon="👋",
    layout="centered"
)

tab = st.sidebar.radio("Choose a tab", ["Query", "Admin"])

if tab == "Query":
    render_query_tab()
elif tab == "Admin":
    render_admin_tab()
