import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

# ---------- LOAD ENV ----------
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------- APP CONFIG ----------
st.set_page_config(
    page_title="BioMaster AI",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 BioMaster AI (Class 9–12)")
st.caption("Real AI Notes • MCQs • Q&A • Doubt Solver")

# ---------- DATA ----------
chapters = {
    "Class 9": ["Cell", "Tissues", "Diversity in Living Organisms"],
    "Class 10": ["Life Processes", "Reproduction", "Heredity"],
    "Class 11": ["Living World", "Plant Kingdom", "Animal Kingdom"],
    "Class 12": ["Reproduction", "Genetics", "Evolution", "Ecology"]
}

# ---------- SIDEBAR ----------
st.sidebar.header("📘 Navigation")
cls = st.sidebar.selectbox("Select Class", chapters.keys())
chapter = st.sidebar.selectbox("Select Chapter", chapters[cls])
mode = st.sidebar.radio(
    "Choose Feature",
    ["AI Notes", "Ask Doubt", "AI MCQs"]
)

# ---------- AI FUNCTION ----------
def ask_ai(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert NEET Biology teacher."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    return response.choices[0].message.content

# ---------- AI NOTES ----------
if mode == "AI Notes":
    st.header(f"📖 AI Notes – {chapter}")

    if st.button("Generate Notes"):
        with st.spinner("Generating NEET-level notes..."):
            prompt = f"""
            Generate detailed NEET-oriented Biology notes
            for Class {cls[-2:]} chapter "{chapter}".
            Use bullet points and clear headings.
            """
            notes = ask_ai(prompt)
            st.markdown(notes)

# ---------- AI DOUBT SOLVER ----------
elif mode == "Ask Doubt":
    st.header("🤖 Ask Biology Doubt")
    doubt = st.text_area("Ask any question from this chapter")

    if st.button("Get Answer"):
        with st.spinner("Thinking like a Biology teacher..."):
            prompt = f"""
            Answer this Biology question clearly for NEET student:
            Chapter: {chapter}
            Question: {doubt}
            """
            answer = ask_ai(prompt)
            st.success(answer)

# ---------- AI MCQs ----------
elif mode == "AI MCQs":
    st.header(f"❓ AI MCQs – {chapter}")

    if st.button("Generate MCQs"):
        with st.spinner("Creating MCQs..."):
            prompt = f"""
            Create 5 NEET-level MCQs from Biology chapter "{chapter}".
            Give options and correct answer clearly.
            """
            mcqs = ask_ai(prompt)
            st.markdown(mcqs)
          streamlit
openai
python-dotenv
biomaster-ai/
│
├── app.py
├── requirements.txt
├── .env        (API key yahan)
└── README.md
