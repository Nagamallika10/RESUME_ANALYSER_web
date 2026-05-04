import streamlit as st
from auth import login_page
from analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer")

# Session state init
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# LOGIN PAGE
if not st.session_state["logged_in"]:
    login_page()

# MAIN APP
else:
    st.title("📄 AI Resume Analyzer")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    job_desc = st.text_area("Paste Job Description")

    if st.button("Analyze"):
        if uploaded_file and job_desc:
            score, suggestions, matched = analyze_resume(uploaded_file, job_desc)

            st.subheader(f"✅ Match Score: {score:.2f}%")

            st.subheader("📌 Matched Keywords")
            st.write(matched)

            st.subheader("💡 Suggestions")
            for s in suggestions:
                st.write("- ", s)

        else:
            st.warning("Please upload resume and enter job description")