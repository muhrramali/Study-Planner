import streamlit as st
import requests

st.title("🧠 AI Personal Study Planner")

syllabus_text = st.text_area("Paste your syllabus here:")
days = st.slider("Select number of study days:", min_value=7, max_value=90, value=30)
priorities = st.text_input("Priority subjects (comma-separated):")

if st.button("Generate Plan"):
    with st.spinner("Analyzing and creating your plan..."):
        res = requests.post("http://127.0.0.1:5000/generate", json={
            "syllabus": syllabus_text,
            "days": days,
            "priorities": priorities
        })
        if res.status_code == 200:
            plan = res.json()["plan"]
            for day, topic in plan.items():
                st.markdown(f"**Day {day}**: {topic}")
        else:
            st.error("Failed to generate study plan.")