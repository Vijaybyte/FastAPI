# frontend.py
# This is the user interface for our application, built with Streamlit.

import streamlit as st
import requests  # To make HTTP requests to our backend

# --- Page Configuration ---
st.set_page_config(
    page_title="Greeter App",
    page_icon="👋",
    layout="centered"
)


# --- UI Elements ---
st.title("👋 Full-Stack Greeter")
st.write("This app demonstrates a simple connection between a Streamlit frontend and a FastAPI backend.")

# Input box for the user's name
name_input = st.text_input("Enter your name:", "World")

# The URL of our FastAPI backend
# When running locally, the default is http://127.0.0.1:8000
BACKEND_URL = "http://127.0.0.1:8000/api/greet"

# A button to trigger the API call
if st.button("Get Greeting"):
    if name_input:
        # --- API Call ---
        try:
            # Parameters to send with the GET request
            params = {"name": name_input}

            # Make the request to the backend
            response = requests.get(BACKEND_URL, params=params)

            # Check if the request was successful
            if response.status_code == 200:
                # Get the JSON data from the response
                data = response.json()
                greeting = data.get("greeting", "Could not retrieve greeting.")

                # Display the greeting
                st.success(greeting)
                st.balloons()
            else:
                st.error(f"Error: Received status code {response.status_code}")
                st.error(response.text)

        except requests.exceptions.ConnectionError:
            st.error("Connection Error: Could not connect to the backend.")
            st.info("Please make sure the FastAPI backend is running. See README.md for instructions.")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")
    else:
        st.warning("Please enter a name.")

# Instructions on how to run the full application
st.info("To see this work, you need to run both the `backend.py` and this `frontend.py` file simultaneously. See `README.md` for instructions.", icon="ℹ️")

# To run this file:
# 1. Open your terminal.
# 2. Make sure you have streamlit and requests installed:
#    pip install streamlit requests
# 3. Run the app with:
#    streamlit run frontend.py
