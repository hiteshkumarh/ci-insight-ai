import streamlit as st

def render_upload_section() -> str:
    """Renders the file uploader and text area, returning the extracted log text."""
    st.markdown("### Provide CI/CD Logs")
    
    # Provide simple UX mechanism to select format
    input_method = st.radio("Choose input method:", ["Paste Log Text", "Upload File (.log or .txt)"], horizontal=True)
    
    log_content = ""
    
    if input_method == "Upload File (.log or .txt)":
        uploaded_file = st.file_uploader("Upload a dump of your Jenkins or CI/CD logs", type=["log", "txt"])
        if uploaded_file is not None:
            try:
                log_content = uploaded_file.getvalue().decode("utf-8")
                st.success(f"File '{uploaded_file.name}' loaded successfully! ({len(log_content)} characters)")
            except Exception as e:
                st.error(f"Error reading file: {e}")
    else:
        log_content = st.text_area("Paste your raw error logs here...", height=250, placeholder="npm ERR! missing script...")
        
    return log_content
