import streamlit as st
from crew.shark_crew import build_shark_crew
from utils.pdf_parser import extract_text_from_pdf

st.set_page_config(page_title="Shark Tank Pitch Stress-Tester", page_icon="🦈", layout="wide")

st.title("🦈 Multi-Agent Shark Tank Pitch Stress-Tester")
st.caption("Upload a pitch deck PDF or paste your startup idea. Four AI agents will fact-check, roast, and rebuild it.")

input_mode = st.radio("Choose input method:", ["Paste Pitch Text", "Upload Pitch Deck (PDF)"], horizontal=True)

pitch_text = ""
if input_mode == "Paste Pitch Text":
    pitch_text = st.text_area(
        "Paste your startup pitch (problem, solution, pricing, traction, ask):",
        height=200,
        placeholder="We are building an AI-powered hyperlocal laundry aggregator for college hostels in India..."
    )
else:
    uploaded_file = st.file_uploader("Upload Pitch Deck PDF", type=["pdf"])
    if uploaded_file:
        pitch_text = extract_text_from_pdf(uploaded_file)
        st.success(f"Extracted {len(pitch_text.split())} words from PDF.")

if st.button("🔥 Enter the Tank", type="primary", disabled=not pitch_text.strip()):
    with st.status("Sharks are reviewing your pitch...", expanded=True) as status:
        st.write("🔍 Market Researcher is searching live competitors...")
        crew, tasks = build_shark_crew(pitch_text)
        result = crew.kickoff()
        status.update(label="Debate complete! Verdict ready.", state="complete", expanded=False)

    # Display structured results in tabs
    tab_verdict, tab_market, tab_vc, tab_tech = st.tabs([
        "🏆 Final Verdict",
        "🔍 Market & Competitors",
        "💰 Skeptical VC",
        "⚙️ Tech Architect",
    ])

    with tab_verdict:
        st.markdown(result.raw)

    with tab_market:
        st.markdown(tasks["research"].output.raw)

    with tab_vc:
        st.markdown(tasks["vc"].output.raw)

    with tab_tech:
        st.markdown(tasks["tech"].output.raw)