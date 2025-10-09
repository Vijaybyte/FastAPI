import streamlit as st
import requests
from requests import RequestException

from config import API_URL


def render_admin_tab():
    st.header("Admin Panel")

    if "setup_done" not in st.session_state:
        st.session_state.setup_done = False

    # Setup button
    if not st.session_state.setup_done:
        if st.button("Run DB Setup"):
            try:
                response = requests.post(f"{API_URL}/setup")
                response.raise_for_status()
                st.success(response.json()["message"])
                st.session_state.setup_done = True
            except RequestException as exc:
                st.error(f"Setup failed: {exc}")
    else:
        st.button("Run DB Setup", disabled=True)

    st.markdown("---")

    # File uploader
    uploaded_file = st.file_uploader("Upload CSV to Ingest", type=["csv"])

    if uploaded_file is not None:
        if st.button("Submit for Ingestion"):
            try:
                # Read file content and send to backend
                file_bytes = uploaded_file.getvalue()
                files = {"file": (uploaded_file.name, file_bytes, "text/csv")}
                response = requests.post(f"{API_URL}/ingest", files=files)

                if response.status_code == 200:
                    st.success(response.json()["message"])
                else:
                    st.error(f"Ingestion failed: {response.text}")
            except RequestException as exc:
                st.error(f"Ingestion failed: {exc}")
