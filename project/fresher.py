from groq import Groq
import streamlit as st
from database import cursor, conn
import os
import pdfplumber

client = Groq(api_key="gsk_your_api_key_here")

UPLOAD_FOLDER = "data/resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()
    return text

def improve_resume(text):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "Analyze resume and suggest improvements and job roles."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content

def fresher_dashboard(user):
    st.title("🎓 Fresher Dashboard")

    uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])
    resume_text = ""

    if uploaded_file:
        path = os.path.join(UPLOAD_FOLDER, f"{user[0]}.pdf")
        with open(path, "wb") as f:
            f.write(uploaded_file.read())

        st.success("Resume uploaded")
        resume_text = extract_text(path)

    if resume_text:
        if st.button("Analyze Resume"):
            feedback = improve_resume(resume_text)
            st.write(feedback)

    st.subheader("🎯 Job Search")

    role = st.text_input("Role")
    location = st.text_input("Location")

    if st.button("Find Jobs"):
        cursor.execute("""
        SELECT * FROM jobs WHERE role LIKE ? AND location LIKE ? AND status='approved'
        """, ('%' + role + '%', '%' + location + '%'))

        jobs = cursor.fetchall()

        for job in jobs:
            st.write(job)

            if st.button(f"Apply {job[0]}", key=f"a{job[0]}"):
                cursor.execute(
                    "INSERT INTO applications (user_id,job_id) VALUES (?,?)",
                    (user[0], job[0])
                )
                conn.commit()
                st.success("Applied")