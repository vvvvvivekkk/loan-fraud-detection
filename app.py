import streamlit as st
import pickle
import re

# Load model & embedder
model = pickle.load(open("model.pkl", "rb"))
embedder = pickle.load(open("embedder.pkl", "rb"))

st.title("Loan Fraud & Harassment Detection System")

input_text = st.text_area("Enter complaint text here:", height=160)

def severity_score(text):
    text = text.lower()

    high_keywords = ["threat", "blackmail", "leak", "contact list", "legal", "extort", "police", "photos", "documents"]
    identity_theft = ["aadhaar", "pan", "aadhar", "otp", "kyc", "id proof"]
    scam_keywords = ["scam", "fake", "fraud", "loan offer", "prize", "bonus"]

    if any(x in text for x in high_keywords): return "High"
    if any(x in text for x in identity_theft): return "High"
    if any(x in text for x in scam_keywords): return "Medium"
    return "Low"

if st.button("Analyze"):
    vector = embedder.encode([input_text])   # ← NEW VECTOR
    category = model.predict(vector)[0]
    severity = severity_score(input_text)

    st.write("### 🔍 Results")
    st.write("**Category:**", category)
    st.write("**Severity:**", severity)
