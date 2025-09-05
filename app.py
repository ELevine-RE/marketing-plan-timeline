import streamlit as st
from marketing_plan_view import render_marketing_plan_view

# Configure page
st.set_page_config(
    page_title="Marketing Plan & Timeline",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main app
def main():
    """
    Main Streamlit application entry point.
    Renders the Marketing Plan & Timeline dashboard.
    """
    render_marketing_plan_view()

if __name__ == "__main__":
    main()
