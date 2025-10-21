
import streamlit as st
import pandas as pd
import json
import cohere
from PIL import Image

# Load and center image using columns
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image(Image.open("chatbot_avatar.png"), width=150)

st.markdown("<h1 style='font-size:28px;'>🤖 Dr. MediBot - Your Health Assistant</h1>", unsafe_allow_html=True)
# 🔑 Cohere API key
co = cohere.Client("EIOvG3bhoCjyOR11zqhJhWs4Pd3kcAoXbVcKnHpu")  # Replace with your key if needed

# Load FAQs
with open("faqs.json", "r") as f:
    faqs = json.load(f)

# Set up page
st.set_page_config(page_title="Medical AI Assistant", page_icon="🩺")

# Apply styling
st.markdown("""
    <style>
    html, body, [class*="css"] {
        background-color: white !important;
        color: black !important;
        font-size: 16px !important;
        font-family: 'Segoe UI', sans-serif;
    }

    .stApp {
        background-color: white !important;
    }

    h1, h2, h3, h4, h5, h6, p, div {
        color: black !important;
    }

    .center-logo {
        display: flex;
        justify-content: center;
        margin-top: -20px;
        margin-bottom: -10px;
    }

    .stTextInput > div > input {
        font-size: 16px !important;
    }

    .stButton > button {
        font-size: 14px !important;
        background-color: #004080 !important;
        color: white !important;
        border-radius: 8px !important;
    }

    .faq-container {
        background-color: #B0E0E6;
        padding: 20px;
        border-radius: 10px;
    }

    .faq-question {
        background-color: #cce6ff;
        padding: 10px;
        border-radius: 8px;
        margin-top: 10px;
        color: black;
    }

    .faq-answer {
        background-color: white;
        padding: 10px;
        border-radius: 8px;
        margin-top: 5px;
        color: black;
    }
    </style>
""", unsafe_allow_html=True)

# 🕒 Quick Things You Need
with st.expander("💡 QUICK THINGS YOU NEED", expanded=False):
    st.markdown(
        """
        <div style='background-color:#e6f2ff; padding: 15px; border-radius: 10px; color: black;'>
            <table style='width:100%; border-collapse: collapse; font-size: 16px; color: black;'>
                <tr style='background-color:#cce6ff;'>
                    <th align='left' style='padding: 10px; color: black;'>Department</th>
                    <th align='left' style='padding: 10px; color: black;'>Timings</th>
                </tr>
                <tr>
                    <td style='padding: 8px;'>Admin</td>
                    <td style='padding: 8px;'>9:00 AM - 7:00 PM</td>
                </tr>
                <tr>
                    <td style='padding: 8px;'>Trauma / Emergency</td>
                    <td style='padding: 8px;'>24 Hours</td>
                </tr>
                <tr>
                    <td style='padding: 8px;'>Doctor Appointments</td>
                    <td style='padding: 8px;'>8:00 AM - 3:00 PM</td>
                </tr>
            </table>
            <p style='margin-top: 15px; font-size: 16px;'><strong>📞 Admin Phone:</strong> +91 998849884</p>
            <p style='font-size: 16px;'><strong>🚑 Ambulance:</strong> 1108</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# 📚 FAQ Section - Using Streamlit Expanders
st.markdown("<h2 style='font-size:22px;'>📚 FAQ SECTION</h2>", unsafe_allow_html=True)

with st.expander("📖 View Frequently Asked Questions", expanded=False):
    for faq in faqs:
        with st.expander(f"❓ {faq['question']}"):
            st.markdown(f"""
                <div style='
                    background-color: white;
                    padding: 12px 18px;
                    border-radius: 8px;
                    border: 2px solid #99ccff;
                    color: black;
                    font-size: 15px;
                    box-shadow: 0 1px 4px rgba(0,0,0,0.1);
                '>
                    {faq['answer']}
                </div>
            """, unsafe_allow_html=True)



# 💬 Ask a Medical Question
st.subheader("💬 Ask a Medical Question")

col1, col2 = st.columns([4, 1])  # Adjusted for tighter horizontal width  # Adjusted for tighter spacing

with col1:
    user_input = st.text_input(
        "Ask a Medical Question here",
        label_visibility="collapsed",
        placeholder="Ask a Medical Question here"
    )

with col2:
    send = st.button("↑", key="send_button")

if send and user_input:
    with st.spinner("Thinking..."):
        try:
            response = co.chat(
                message=user_input,
                model="command-r"
            )
            answer = response.text
            st.info(answer)
        except Exception as e:
            st.error("⚠️ Error from Cohere: " + str(e))
