import streamlit as st
from typing import Dict, Any

def render_analysis_result(result_dict: Dict[str, Any]):
    """Displays the structured backend JSON result cleanly in Streamlit."""
    st.markdown("---")
    st.markdown("### Analysis Results")
    
    # Extract keys
    error_type = result_dict.get("error_type", "Unknown")
    root_cause = result_dict.get("root_cause", "N/A")
    fix_suggestion = result_dict.get("fix_suggestion", "N/A")
    confidence = result_dict.get("confidence_score", 0.0)
    source = result_dict.get("source", "unknown")
    matched_line = result_dict.get("matched_line", None)
    
    # Color-coded UI for confidence
    conf_color = "green" if confidence >= 0.85 else "orange" if confidence >= 0.6 else "red"
    
    st.error(f"**Error Type:** {error_type}")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.info(f"**Root Cause:**\n\n{root_cause}")
    with col2:
        st.markdown(f"**Confidence:** <span style='color:{conf_color}'>{int(confidence * 100)}%</span>", unsafe_allow_html=True)
        st.markdown(f"**Engine:** `{source}`")
    
    st.success(f"**Fix Suggestion:**\n\n{fix_suggestion}")
    
    if matched_line:
        with st.expander("View Exact Matched Error Line"):
            st.code(matched_line, language="text")
            
    with st.expander("View Raw JSON Output"):
        st.json(result_dict)
