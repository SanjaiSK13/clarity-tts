import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Getting API Key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.title("Clarity AI: Complaint Summarizer")
st.subheader("Helping support agents resolve tickets faster")

# Defining the Logic
def summarize_complaint(text, key):
    genai.configure(api_key=key)
    model = genai.GenerativeModel('gemini-flash-latest')
    
    prompt = f"""
    You are a travel support assistant. Summarize the following customer complaint into:
    1. **Core Issue**: (One sentence)
    2. **Sentiment**: (Positive/Neutral/Negative)
    3. **Action Required**: (What should the agent do?)
    
    Complaint: {text}
    """
    
    response = model.generate_content(prompt)
    return response.text

# Streamlit UI
complaint_text = st.text_area("Paste customer complaint here:")

if st.button("Summarize Complaint"):
    if not api_key:
        st.error("API Key not found! Please check your .env file.")
    elif complaint_text:
        with st.spinner("AI is analyzing the complaint..."):
            try:
                summary = summarize_complaint(complaint_text, api_key)
                st.markdown("### AI Summary:")
                st.write(summary)
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please paste a complaint to summarize.")