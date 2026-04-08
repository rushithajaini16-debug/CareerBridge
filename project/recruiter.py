import streamlit as st
from database import cursor, conn

def recruiter_dashboard(user):
    st.title("💼 Recruiter Dashboard")

    menu = st.sidebar.selectbox("Menu", ["Post Job", "My Jobs", "Applicants"])

    if menu == "Post Job":
        company = st.text_input("Company")
        role = st.text_input("Role")
        salary = st.text_input("Salary")
        location = st.text_input("Location")

        if st.button("Post Job"):
            cursor.execute("""
            INSERT INTO jobs (recruiter_id,company,role,salary,location,status)
            VALUES (?,?,?,?,?,?)
            """, (user[0], company, role, salary, location, "pending"))
            conn.commit()
            st.success("Job Posted")

    elif menu == "My Jobs":
        cursor.execute("SELECT * FROM jobs WHERE recruiter_id=?", (user[0],))
        jobs = cursor.fetchall()

        for job in jobs:
            st.write(job)

    elif menu == "Applicants":
        cursor.execute("""
        SELECT users.name, jobs.role
        FROM applications
        JOIN users ON applications.user_id = users.id
        JOIN jobs ON applications.job_id = jobs.id
        WHERE jobs.recruiter_id=?
        """, (user[0],))

        apps = cursor.fetchall()

        for a in apps:
            st.write(a)