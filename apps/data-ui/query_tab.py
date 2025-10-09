import streamlit as st
import requests
from requests import RequestException

from config import API_URL



# --- UI Elements ---
st.title("👋 Full-Stack Greeter")
st.write("This app demonstrates a simple connection between a Streamlit frontend and a FastAPI backend.")

# Input box for the user's name
name_input = st.text_input("Enter your name:", "World")



# A button to trigger the API call
def render_query_tab():
    st.header("Semantic Search")
    query = st.text_input("Enter your query:")
    if query:
        try:
            response = requests.get(f"{API_URL}/search", params={"query": query})
            response.raise_for_status()
            results = response.json()
            st.subheader("Top Matches:")
            for item in results:
                st.write(item["content"])
        except RequestException as exc:
            st.error(f"Query failed: {exc}")

