import streamlit as st
import joblib

# Page Configuration
st.set_page_config(
    page_title="SpamGuard | Message Detection",
    page_icon="🛡️",
    layout="wide"
)

# Load Model
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Professional CSS
st.markdown("""
<style>
.stApp {
    background: #f3f6fb;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

.hero {
    background: linear-gradient(120deg, #102344, #245b91);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    margin-bottom: 8px;
}

.hero p {
    color: #dce8f7;
    font-size: 16px;
}

.info-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e0e7f0;
    margin-bottom: 15px;
}

.result-spam {
    background: #fff0f0;
    border-left: 6px solid #dc3545;
    padding: 22px;
    border-radius: 10px;
    color: #9f1d2c;
    font-size: 22px;
    font-weight: bold;
}

.result-ham {
    background: #eaf8f0;
    border-left: 6px solid #198754;
    padding: 22px;
    border-radius: 10px;
    color: #146c43;
    font-size: 22px;
    font-weight: bold;
}

.stButton > button {
    background: #174a7e;
    color: white;
    border-radius: 9px;
    border: none;
    height: 48px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #0d3158;
    color: white;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.title("🛡️ SpamGuard")
    st.caption("Machine Learning Project")

    st.divider()

    st.subheader("Project Information")
    st.write("*Algorithm:*")
    st.write("Multinomial Naive Bayes")

    st.write("*Dataset:*")
    st.write("SMS Spam Collection")

    st.write("*Language:*")
    st.write("Python")

    st.write("*Framework:*")
    st.write("Streamlit")

    st.divider()
    st.caption("Spam Message Detection System")


# Main Header
st.markdown("""
<div class="hero">
    <h1>🛡️ Spam Message Detection</h1>
    <p>Intelligent SMS classification using Machine Learning</p>
    <p>Detect unwanted messages quickly and easily.</p>
</div>
""", unsafe_allow_html=True)


# Main Layout
left, right = st.columns([2, 1])

with left:
    st.markdown("### 📩 Message Analyzer")
    st.write("Enter your SMS message below to analyze it.")

    message = st.text_area(
        "Message Input",
        placeholder="Type or paste your message here...",
        height=170
    )

    check = st.button(
        "🔍 Analyze Message",
        use_container_width=True
    )

    if check:
        if not message.strip():
            st.warning("Please enter a message first.")

        else:
            message_vector = vectorizer.transform([message])
            prediction = model.predict(message_vector)

            st.markdown("### Analysis Result")

            if prediction[0] == 1:
                st.markdown("""
                <div class="result-spam">
                    🚨 SPAM MESSAGE DETECTED
                    <p style="font-size:15px; font-weight:normal;">
                    This message has been classified as unwanted spam.
                    </p>
                </div>
                """, unsafe_allow_html=True)

            else:
                st.markdown("""
                <div class="result-ham">
                    ✅ NORMAL MESSAGE (HAM)
                    <p style="font-size:15px; font-weight:normal;">
                    This message has been classified as a normal message.
                    </p>
                </div>
                """, unsafe_allow_html=True)


with right:
    st.markdown("### ⚙️ How It Works")

    st.markdown("""
    <div class="info-card">
        <h4>01. Input Message</h4>
        <p>Enter an SMS message for checking.</p>
    </div>

    <div class="info-card">
        <h4>02. Text Processing</h4>
        <p>The message is converted into numerical features.</p>
    </div>

    <div class="info-card">
        <h4>03. ML Prediction</h4>
        <p>Naive Bayes analyzes the message.</p>
    </div>

    <div class="info-card">
        <h4>04. Final Result</h4>
        <p>The system displays Spam or Normal.</p>
    </div>
    """, unsafe_allow_html=True)


# Footer
st.divider()

st.markdown("""
<div style="text-align:center; padding:15px; color:#64748b;">
    <b>SpamGuard</b> | Machine Learning Academic Project<br>
    Developed using Python, Scikit-learn and Streamlit
</div>
""", unsafe_allow_html=True)