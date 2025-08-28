"""
Data Visualization Page for Thesys + Streamlit Demo
"""

import streamlit as st
from streamlit_thesys import visualize
from typing import Any
import json
import pandas as pd
import sys
import os

# Add parent directory to path to import utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import setup_api_key, show_page_header
from demo_data import COMPREHENSIVE_BUSINESS_DATAFRAME

# Configure the page
st.set_page_config(
    page_title="Data Visualization - Thesys Demo", page_icon="📊", layout="wide"
)

# Show page header
show_page_header(
    "📊 Data Visualization",
    "Upload your data files or use demo datasets to create AI-powered visualizations with natural language instructions.",
)

# Setup API key
API_KEY, client = setup_api_key()

if not API_KEY:
    st.stop()

# Main content
st.markdown("### Upload Your Data")
st.write("Choose a data file to upload, or select from our demo datasets below.")

data_input: Any = None  # Initialize with None to allow proper type inference
data_source = ""

# Primary file upload section
uploaded_file = st.file_uploader(
    "Choose a data file",
    type=["csv", "xlsx", "xls", "json"],
    help="Upload CSV, Excel, or JSON files for visualization",
)

if uploaded_file is not None:
    try:
        # Process different file types with proper encoding handling
        if uploaded_file.name.endswith(".csv"):
            # Try multiple encodings for CSV files
            encodings_to_try = [
                "utf-8",
                "utf-8-sig",
                "latin-1",
                "cp1252",
                "iso-8859-1",
            ]
            data_input = None

            for encoding in encodings_to_try:
                try:
                    # Reset file pointer
                    uploaded_file.seek(0)
                    data_input = pd.read_csv(uploaded_file, encoding=encoding)
                    break
                except (UnicodeDecodeError, UnicodeError):
                    continue

            if data_input is None:
                raise ValueError(
                    "Could not decode the CSV file with any supported encoding"
                )

            data_source = f"Uploaded CSV file: {uploaded_file.name}"
            st.success(f"✅ Successfully loaded {uploaded_file.name}")

            # Show data preview
            st.markdown("#### Data Preview")
            st.dataframe(data_input.head(), use_container_width=True)

            # Show data info
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", len(data_input))
            with col2:
                st.metric("Columns", len(data_input.columns))
            with col3:
                st.metric("Data Types", len(data_input.dtypes.unique()))

        elif uploaded_file.name.endswith((".xlsx", ".xls")):
            # Excel files typically handle encoding better
            uploaded_file.seek(0)
            data_input = pd.read_excel(uploaded_file)
            data_source = f"Uploaded Excel file: {uploaded_file.name}"
            st.success(f"✅ Successfully loaded {uploaded_file.name}")

            # Show data preview
            st.markdown("#### Data Preview")
            st.dataframe(data_input.head(), use_container_width=True)

            # Show data info
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", len(data_input))
            with col2:
                st.metric("Columns", len(data_input.columns))
            with col3:
                st.metric("Data Types", len(data_input.dtypes.unique()))

        elif uploaded_file.name.endswith(".json"):
            # Handle JSON with proper encoding
            uploaded_file.seek(0)
            try:
                # Try UTF-8 first (most common for JSON)
                json_content = uploaded_file.read().decode("utf-8")
                json_data = json.loads(json_content)
            except UnicodeDecodeError:
                # Fallback to other encodings
                uploaded_file.seek(0)
                json_content = uploaded_file.read().decode("utf-8-sig")
                json_data = json.loads(json_content)

            data_input = json_data
            data_source = f"Uploaded JSON file: {uploaded_file.name}"
            st.success(f"✅ Successfully loaded {uploaded_file.name}")

            # Show JSON preview
            st.markdown("#### Data Preview")
            st.json(data_input)

    except ValueError as e:
        st.error(f"❌ Encoding error: {str(e)}")
        st.info(
            "💡 Try saving your file with UTF-8 encoding, or use Excel format (.xlsx) instead."
        )
        data_input = None
    except Exception as e:
        st.error(f"❌ Error reading file: {str(e)}")
        st.info("Please check your file format and try again.")
        data_input = None

# Demo data option (only show if no file uploaded)
if uploaded_file is None:
    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown("### Or Try Our Demo Dataset")
        st.markdown(
            "**Comprehensive Business Dataset** - A large dataset with sales, customer, and operational data across multiple regions and time periods"
        )

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)  # Add spacing to align with header
        if st.button("Load Demo Data", key="load_demo", type="primary"):
            # Store demo data in session state
            st.session_state.demo_data = COMPREHENSIVE_BUSINESS_DATAFRAME
            st.session_state.demo_data_source = (
                "Demo dataset: Comprehensive Business Data"
            )
            st.session_state.demo_data_name = "Comprehensive Business Dataset"
            st.rerun()

# Check if demo data is loaded in session state
if uploaded_file is None and hasattr(st.session_state, "demo_data"):
    data_input = st.session_state.demo_data
    data_source = st.session_state.demo_data_source
    st.success(f"✅ Loaded demo dataset: {st.session_state.demo_data_name}")

    # Show data preview
    st.markdown("#### Data Preview")
    st.dataframe(data_input.head(), use_container_width=True)

    # Show data info
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Rows", len(data_input))
    with col2:
        st.metric("Columns", len(data_input.columns))
    with col3:
        st.metric("Data Types", len(data_input.dtypes.unique()))
    with col4:
        if st.button("Clear Demo Data", key="clear_demo", type="secondary"):
            del st.session_state.demo_data
            del st.session_state.demo_data_source
            del st.session_state.demo_data_name
            st.rerun()

# Instructions and generate button
if data_input is not None:
    st.markdown("---")
    st.markdown("### Create Your Visualization")

    instructions = st.text_area(
        "Visualization Instructions (optional):",
        value="",
        height=100,
        help="Provide specific instructions for how you want the data visualized. Leave empty for automatic visualization.",
        placeholder="e.g., 'Create a bar chart showing sales by month' or 'Generate a line graph with trend analysis'",
    )

    # Generate visualization button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button(
            "🎨 Generate Visualization",
            type="primary",
            key="visualize_btn",
            use_container_width=True,
        ):
            with st.spinner(
                f"🔄 Calling Thesys Visualize API with {data_source.lower()}..."
            ):
                try:
                    # Call the thesys_visualize function with instructions
                    visualize(
                        instructions=instructions, data=data_input, api_key=API_KEY
                    )
                except Exception as e:
                    st.error(f"❌ Error generating visualization: {str(e)}")
                    st.info(
                        "Please check your API key and internet connection, then try again."
                    )
else:
    # Show helpful message when no data is loaded
    st.info(
        "📤 Upload a file above or load demo data to get started with visualizations."
    )


# Navigation
st.markdown("---")
col1, col2 = st.columns(2)
with col1:
    if st.button("🏠 Back to Home", key="nav_home"):
        st.switch_page("main.py")
with col2:
    if st.button("💬 Try AI Chat →", key="nav_chat"):
        st.switch_page("pages/2_💬_AI_Chat.py")
