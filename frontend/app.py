import streamlit as st
from components.upload import render_upload_section
from components.results import render_analysis_result
from services.api import analyze_log

st.set_page_config(
    page_title="CI Insight AI",
    page_icon="🔍",
    layout="centered"
)

st.title("CI Insight AI – CI/CD Failure Analyzer")
st.markdown("Analyze raw build logs from Jenkins, GitHub Actions, or any CI system to detect and fix common issues.")

# 1. Inputs Section
log_text = render_upload_section()

# 2. Analyze Submission Section
if st.button("Analyze Logs", type="primary", use_container_width=True):
    if not log_text or not log_text.strip():
        # Validate empty output
        st.warning("Please provide log content to analyze (upload a file or paste text).")
    else:
        # Show elegant spinner loading
        with st.spinner("Analyzing log errors... (this may take a short moment using LLMs)"):
            success, result = analyze_log(log_text)
            
            if success:
                render_analysis_result(result)
            else:
                st.error(result.get("error", "An unknown formatting error occurred."))
