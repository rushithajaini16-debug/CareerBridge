import streamlit as st
from database import cursor, conn
import bcrypt

def register():
    st.subheader("📝 Register")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Fresher", "Recruiter", "Admin"])

    if st.button("Register"):
        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        if cursor.fetchone():
            st.error("Email already exists")
        else:
            hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
            cursor.execute(
                "INSERT INTO users (name,email,password,role) VALUES (?,?,?,?)",
                (name, email, hashed, role)
            )
            conn.commit()
            st.success("Registered Successfully")

def login():
    st.subheader("🔑 Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        user = cursor.fetchone()

        if user and bcrypt.checkpw(password.encode(), user[3]):
            st.session_state["user"] = user
            st.session_state.page = "dashboard"
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Credentials")