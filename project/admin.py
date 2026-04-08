import streamlit as st
from database import cursor, conn

def admin_dashboard():
    st.title("🛡️ Admin Panel")

    cursor.execute("SELECT * FROM jobs WHERE status='pending'")
    jobs = cursor.fetchall()

    for job in jobs:
        st.write(job)

        if st.button(f"Approve {job[0]}"):
            cursor.execute(
                "UPDATE jobs SET status='approved' WHERE id=?",
                (job[0],)
            )
            conn.commit()

        if st.button(f"Reject {job[0]}"):
            cursor.execute(
                "DELETE FROM jobs WHERE id=?",
                (job[0],)
            )
            conn.commit()