"""
Shared utilities for the Thesys Streamlit Demo
"""

import streamlit as st
import os
from openai import OpenAI


def setup_api_key():
    """
    Handle API key setup and return the key and OpenAI client.
    Returns tuple of (api_key, client) or (None, None) if no valid key.
    """
    # Check for API key from secrets or environment
    st.info("Get your API key from: https://console.thesys.dev")

    # Add input field for API key in the UI
    user_api_key = st.text_input(
        "Enter your Thesys API Key:",
        type="password",
        help="Your API key will be used for this session only",
        key="api_key_input",
    )

    if user_api_key:
        API_KEY = user_api_key
        st.success("✅ API key provided! You can now use the features below.")
    else:
        st.info("👆 Please enter your API key above to continue")
        return None, None

    # Initialize the OpenAI client with Thesys base URL
    client = OpenAI(api_key=API_KEY, base_url="https://api.thesys.dev/v1/embed")

    return API_KEY, client


def show_page_header(title, description=None):
    """
    Show a consistent page header across all pages.
    """
    st.title(title)
    if description:
        st.markdown(description)
    st.markdown("---")
