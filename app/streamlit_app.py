import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from classification.email_classifier import classify_email, detect_priority
from tone.tone_detector import detect_tone
from generation.reply_generator import generate_reply

# Page setup
st.set_page_config(
    page_title="AI Email Automation Platform",
    page_icon="📨",
    layout="wide"
)

# ---------- STYLES ----------
st.markdown("""
<style>
.main {
    background-color: #f4f7fb;
}
.header {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #1f3c88;
}
.subheader {
    text-align: center;
    font-size: 18px;
    color: #555;
}
.card {
    background-color: white;
    color:black;
    font-size: 16px;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    margin-top: 15px;
}
.badge {
    padding: 6px 14px;
    border-radius: 20px;
    font-weight: bold;
    color: white;
    display: inline-block;
}
.footer {
    text-align: center;
    color: gray;
    font-size: 14px;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown('<div class="header">📧 AI Email Automation Platform</div>', unsafe_allow_html=True)
st.markdown('<div class="subheader">Smart classification • Tone detection • Priority analysis • Auto replies</div>', unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.title("⚙️ Controls")
st.sidebar.info("Use this panel to test examples quickly")

example_choice = st.sidebar.selectbox(
    "📩 Load Sample Email",
    [
        "None",
        "Sales – Pricing & Plans",
        "Support – Issue / Complaint",
        "HR – Leave / Job Query",
        "Positive Feedback",
        "General Inquiry"
    ]
)

example_texts = {
    "Sales – Pricing & Plans": "I am interested in your pricing plans and subscription details. Please share more information.",
    "Support – Issue / Complaint": "My application is not working properly and I am facing repeated errors.",
    "HR – Leave / Job Query": "I would like to know the leave policy and working hours.",
    "Positive Feedback": "Thank you for the excellent service and quick response!",
    "General Inquiry": "Please provide more information about your organization."
}

# ---------- MAIN INPUT ----------
email = st.text_area(
    "✍️ Paste or type your email below:",
    height=180,
    value=example_texts.get(example_choice, ""),
    placeholder="Type your email message here..."
)

analyze = st.button("🚀 Analyze Email")

# ---------- PROCESS ----------
if analyze:
    if email.strip() == "":
        st.warning("⚠️ Please enter email content before analysis.")
    else:
        category = classify_email(email)
        tone = detect_tone(email)
        priority = detect_priority(email)
        reply = generate_reply(email, category, tone, priority)

        # Confidence score (simple logic)
        confidence_map = {
            "High": "90%",
            "Medium": "70%",
            "Low": "50%"
        }

        st.markdown("## 📊 Analysis Summary")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.success(f"📌 Category\n\n**{category}**")

        with col2:
            st.info(f"🎭 Tone\n\n**{tone}**")

        with col3:
            st.warning(f"⚡ Priority\n\n**{priority}**")

        with col4:
            st.info(f"📈 Confidence\n\n**{confidence_map[priority]}**")

        # Email preview
        st.markdown("### 📨 Email Preview")
        st.markdown(
            f"<div class='card'><b>User Email:</b><br>{email}</div>",
            unsafe_allow_html=True
        )

        # Generated reply
        st.markdown("### ✉️ Auto-Generated Reply")
        st.markdown(
            f"<div class='card'>{reply}</div>",
            unsafe_allow_html=True
        )

        # Explanation
        st.markdown("### 🧠 System Explanation")
        st.write(
            f"This email was classified as **{category}**, detected with a **{tone} tone**, "
            f"and assigned **{priority} priority**. "
            "Based on these factors, the system generated a suitable automated reply."
        )

# Footer
st.markdown("---")
st.markdown(
    "<div class='footer'>✨ AI Email Automation Platform | Built with Python & Streamlit | For Academic & Internship Use ✨</div>",
    unsafe_allow_html=True
)
