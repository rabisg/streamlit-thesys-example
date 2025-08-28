"""
AI Chat Page for Thesys + Streamlit Demo
"""

import streamlit as st
from streamlit_thesys import render_response
from streamlit_thesys.demo_data import DEFAULT_USER_MESSAGE
import sys
import os

# Add parent directory to path to import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import setup_api_key, show_page_header

# Configure the page
st.set_page_config(page_title="AI Chat - Thesys Demo", page_icon="💬", layout="wide")

# Show page header
show_page_header("💬 AI Chat", "Interact with AI models through the Thesys C1 API.")

# Setup API key
API_KEY, client = setup_api_key()

if not API_KEY:
    st.stop()

# User input for custom messages
user_message = st.text_input(
    "Enter your message:",
    value=DEFAULT_USER_MESSAGE,
    help="Type a message to send to LLM",
)

if st.button("Send Message", type="primary"):
    with st.spinner("Calling Thesys C1 API..."):
        try:
            # Send the user message to the Thesys C1 API
            response = client.chat.completions.create(
                model="c1/anthropic/claude-sonnet-4/v-20250815",
                messages=[{"role": "user", "content": user_message}],
            )

            # Extract the response content
            c1_response = response.choices[0].message.content

            st.success("✅ Successfully received response from Thesys C1 API")

            # Store the response in session state for persistence
            st.session_state.c1_response = c1_response

        except Exception as e:
            st.error(f"❌ Error calling Thesys API: {str(e)}")
            st.info("Make sure you have a valid API key and internet connection")
            # Fallback to a demo response
            st.session_state.c1_response = f"Demo response for: '{user_message}' - This is a fallback since the API call failed."

# Render the response using the Thesys component
if hasattr(st.session_state, "c1_response"):
    st.subheader("C1 Component Response:")
    action = render_response(st.session_state.c1_response)
    if action:
        st.write("User indicated the next turn. Next action:")
        st.write(action)
else:
    st.info("👆 Click 'Send Message' to see the Thesys C1 component in action!")

# Navigation
st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    if st.button("🏠 Back to Home", key="nav_home"):
        st.switch_page("main.py")
with col2:
    if st.button("📊 Try Data Visualization →", key="nav_viz"):
        st.switch_page("pages/1_📊_Data_Visualization.py")
