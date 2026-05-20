import os
import streamlit as st
from openai import OpenAI

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------
st.set_page_config(
    page_title="Cybersecurity Incident Analyzer",
    page_icon="🛡️",
    layout="wide"
)

# ---------------------------------------------------
# OPENAI CLIENT
# ---------------------------------------------------
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------
st.markdown("""
<style>
.main-title {
    font-size: 40px;
    font-weight: bold;
    color: #d32f2f;
}

.sub-text {
    font-size: 18px;
    color: #555;
}

.result-box {
    background-color: #f4f6f9;
    padding: 20px;
    border-radius: 10px;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------
st.markdown(
    '<p class="main-title">🛡️ GenAI Cybersecurity Incident Analyzer</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-text">AI-powered reasoning-based threat analysis for Enterprise SOC monitoring.</p>',
    unsafe_allow_html=True
)

# ---------------------------------------------------
# USER INPUT
# ---------------------------------------------------
incident_input = st.text_area(
    "Enter Cybersecurity Incident Details",
    height=250,
    placeholder="""
Example:
Multiple failed login attempts detected from foreign IP addresses.
Several employee accounts locked.
Suspicious PowerShell execution observed on finance server.
Unusual outbound traffic detected.
"""
)

analysis_mode = st.selectbox(
    "Select Analysis Depth",
    [
        "Basic Threat Analysis",
        "Advanced SOC Investigation",
        "Enterprise Risk Assessment"
    ]
)

# ---------------------------------------------------
# PROMPT TEMPLATE
# ---------------------------------------------------
def build_prompt(incident, mode):

    prompt = f"""
You are an AI Cybersecurity Incident Analyzer working for an Enterprise SOC.

Your task is to analyze cybersecurity incidents using Chain-of-Thought reasoning.

Analysis Mode:
{mode}

Incident Details:
{incident}

Perform the following analysis step-by-step:

Step 1: Identify the type of cyber attack.
Step 2: Detect attack patterns and suspicious behavior.
Step 3: Determine the severity level (Low / Medium / High / Critical).
Step 4: Identify affected systems and business impact.
Step 5: Explain vulnerabilities exploited.
Step 6: Recommend mitigation and prevention strategies.
Step 7: Suggest SOC monitoring improvements.

Requirements:
- Use cybersecurity terminology.
- Use reasoning-based analysis.
- Follow enterprise SOC standards.
- Provide actionable recommendations.

Output Format:

1. Attack Type
2. Attack Pattern Analysis
3. Severity Assessment
4. Affected Systems
5. Vulnerability Analysis
6. Mitigation Strategy
7. Prevention Recommendations
8. SOC Monitoring Enhancements
"""

    return prompt

# ---------------------------------------------------
# ANALYZE BUTTON
# ---------------------------------------------------
if st.button("🔍 Analyze Incident"):

    if not incident_input.strip():
        st.warning("Please enter incident details.")
    else:

        with st.spinner("Analyzing cybersecurity incident..."):

            try:

                prompt = build_prompt(
                    incident_input,
                    analysis_mode
                )

                response = client.chat.completions.create(
                    model="gpt-4.1-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an expert SOC cybersecurity analyst."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=0.3,
                    max_tokens=1200
                )

                result = response.choices[0].message.content

                st.success("Incident analysis completed.")

                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.markdown(result)
                st.markdown('</div>', unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Error: {e}")

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------
st.markdown("---")
st.markdown(
    "Developed using Streamlit + OpenAI API + Chain-of-Thought Prompt Engineering."
)
