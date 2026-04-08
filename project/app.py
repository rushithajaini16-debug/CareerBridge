import streamlit as st
from database import create_tables
from auth import login, register
from fresher import fresher_dashboard
from recruiter import recruiter_dashboard
from admin import admin_dashboard

create_tables()

st.sidebar.title("CareerBridge")

if "page" not in st.session_state:
    st.session_state.page = "login"

if st.session_state.page == "login":
    choice = st.sidebar.selectbox("Menu", ["Login", "Register"])

    if choice == "Login":
        login()
    else:
        register()

if "user" in st.session_state:
    st.session_state.page = "dashboard"

if st.session_state.page == "dashboard":
    user = st.session_state["user"]

    if st.sidebar.button("Logout"):
        st.session_state.clear()
        st.rerun()

    if user[4] == "Fresher":
        fresher_dashboard(user)

    elif user[4] == "Recruiter":
        recruiter_dashboard(user)

    elif user[4] == "Admin":
        admin_dashboard()