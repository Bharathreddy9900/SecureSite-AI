import streamlit as st
from utils.website_checker import check_website
from ai.gemini import generate_report

st.set_page_config(
    page_title="SecureSite AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SecureSite AI")
st.subheader("AI Website Security Checker")

st.markdown("---")

website = st.text_input(
    "Enter Website URL",
    placeholder="https://google.com"
)

if st.button("🔍 Analyze Website"):

    if website.strip() == "":
        st.warning("Please enter a website URL.")

    else:

        with st.spinner("Analyzing website..."):

            result = check_website(website)

        st.success("✅ Analysis Completed Successfully")

        # -----------------------------
        # Dashboard
        # -----------------------------
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🌐 Website Status", result["status"])
            st.metric("📄 Status Code", result["status_code"])

        with col2:
            st.metric("⚡ Response Time", f"{result['response_time']} ms")
            st.metric("🌍 IP Address", result["ip"])

        with col3:
            st.metric("🔒 HTTPS", result["https"])
            st.metric("🛡️ Security Score", f"{result['score']}/100")

        st.markdown("---")

        # -----------------------------
        # Risk Level
        # -----------------------------
        if "Low" in result["risk"]:
            st.success(f"🟢 Risk Level: {result['risk']}")
        elif "Medium" in result["risk"]:
            st.warning(f"🟡 Risk Level: {result['risk']}")
        else:
            st.error(f"🔴 Risk Level: {result['risk']}")

        st.markdown("---")

        # -----------------------------
        # Gemini AI Report
        # -----------------------------
        st.subheader("🤖 AI Security Report")

        with st.spinner("Generating AI Report..."):

            report = generate_report(result)

        st.info(report)