import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

model = genai.GenerativeModel("gemini-2.5-flash")


def generate_report(result):

    prompt = f"""
You are a cybersecurity expert.

Analyze the following website.

Website Status: {result['status']}
Status Code: {result['status_code']}
Response Time: {result['response_time']} ms
HTTPS: {result['https']}
IP Address: {result['ip']}
Security Score: {result['score']}
Risk Level: {result['risk']}

Generate a report with:

1. Security Summary
2. Possible Risks
3. Recommendations

Keep the report short (under 150 words).
"""

    response = model.generate_content(prompt)

    return response.text