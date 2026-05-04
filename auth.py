import streamlit as st

def login_page():
    st.title("🔐 Login Page")

    choice = st.radio("Select Option", ["Login", "Skip"])

    if choice == "Login":
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username == "admin" and password == "1234":
                st.session_state["logged_in"] = True
                st.success("Login successful")
            else:
                st.error("Invalid credentials")

    if choice == "Skip":
        if st.button("Skip Login"):
            st.session_state["logged_in"] = True