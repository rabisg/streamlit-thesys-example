import streamlit as st

# Configure the page
st.set_page_config(
    page_title="Thesys + Streamlit Demo",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Welcome content
st.markdown("## Welcome to the Thesys Demo!")

st.markdown(
    """
This multi-page application demonstrates the powerful capabilities of **Thesys** integrated with **Streamlit**.
Navigate through the different pages using the sidebar to explore various features.
"""
)


col1, col2 = st.columns(2)

with col1:
    st.markdown("### Data Visualization")
    st.markdown(
        """
        Upload your data files (CSV, Excel, JSON) or use demo datasets to create AI-powered visualizations with natural language instructions.
        """
    )
    if st.button(
        "📊 Go to Data Visualization",
        key="nav_viz",
        help="Upload data and create visualizations",
    ):
        st.switch_page("pages/1_📊_Data_Visualization.py")

with col2:
    st.markdown("### AI Chat")
    st.markdown(
        """
        Interact with SOTA AI models through the Thesys C1 API for intelligent conversations and responses.
        """
    )
    if st.button("💬 Go to AI Chat", key="nav_chat", help="Chat with AI models"):
        st.switch_page("pages/2_💬_AI_Chat.py")


# Getting started section
st.markdown("## Getting Started")

with st.expander("🔑 Setting up your API Key", expanded=True):
    st.markdown(
        """
    To use this demo, you'll need a **Thesys API key**:

    1. Visit [console.thesys.dev](https://console.thesys.dev) to get your API key
    2. You can enter it on any page when prompted, or set it as an environment variable
    3. Your API key is only used for the current session and is not stored

    **Environment Variable Setup (Optional):**
    ```bash
    export THESYS_API_KEY="your-api-key-here"
    ```

    **Streamlit Secrets Setup (Optional):**
    Add to `.streamlit/secrets.toml`:
    ```toml
    THESYS_API_KEY = "your-api-key-here"
    ```
    """
    )

# Footer
st.markdown("---")
st.markdown(
    """
<div style="text-align: center; color: #666;">
    <p>Built with ❤️ using <a href="https://streamlit.io">Streamlit</a> and <a href="https://thesys.dev">Thesys</a></p>
</div>
""",
    unsafe_allow_html=True,
)
