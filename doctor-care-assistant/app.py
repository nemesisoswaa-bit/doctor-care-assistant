import pandas as pd
import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Doctor Care Assistant",
    page_icon="🩺",
    layout="centered"
)

# ---------------- TITLE ----------------
st.markdown(
    """
    <h1 style="text-align:center;">🩺 Doctor Care Assistant</h1>
    <p style="text-align:center; color: gray;">
    Get quick guidance on possible conditions & doctors based on symptoms
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/symptoms.csv")

# ---------------- USER INPUT ----------------
st.subheader("📝 Enter Symptoms")

symptoms_input = st.text_input(
    "Enter symptoms (comma separated)",
    placeholder="e.g. fever, cough, headache"
)

# ---------------- LOGIC ----------------
if symptoms_input:
    symptoms = [s.strip() for s in symptoms_input.split(",")]

    results = df[df["Symptom"].str.lower().isin(
        [s.lower() for s in symptoms]
    )]

    if not results.empty:
        st.subheader("🔍 Possible Results")

        for _, row in results.iterrows():
            st.markdown(
                f"""
                <div style="
                    border-radius: 12px;
                    padding: 15px;
                    margin-bottom: 15px;
                    background-color: #f9f9f9;
                    box-shadow: 0px 2px 6px rgba(0,0,0,0.1);
                ">
                    <h4>🦠 Condition: {row['Disease']}</h4>
                    <p><b>👨‍⚕️ Doctor:</b> {row['Recommended Doctor']}</p>
                    <p><b>⚠️ Severity:</b> {row['Severity (1-5)']} / 5</p>
                    <p><b>🚨 Urgency:</b> {row['Urgency']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.warning("❌ No matching symptoms found. Please consult a doctor.")

# ---------------- FOOTER ----------------
st.divider()
st.markdown(
    "<p style='text-align:center; color: gray;'>Built with ❤️ using Streamlit</p>",
    unsafe_allow_html=True
)
