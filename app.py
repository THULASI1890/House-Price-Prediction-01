import streamlit as st
import pandas as pd
import numpy as np
import joblib
import time

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="HouseAI",
    page_icon="🏠",
    layout="wide"
)

# ============================================================
# LOGIN CREDENTIALS
# ============================================================

USER_EMAIL = "kthulasi890@gmail.com"
USER_PASSWORD = "Thulasi@2007"

# ============================================================
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

try:
    model = load_model()
except Exception as e:
    st.error("❌ model.pkl could not be loaded.")
    st.code(str(e))
    st.stop()

# ============================================================
# SESSION STATE
# ============================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "history" not in st.session_state:
    st.session_state.history = []

# ============================================================
# CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at top left, rgba(56,189,248,0.15), transparent 30%),
        radial-gradient(circle at bottom right, rgba(139,92,246,0.15), transparent 30%),
        #020617;
}

#MainMenu, header, footer { visibility: hidden; }

.login-card {
    padding: 40px;
    border-radius: 25px;
    background: rgba(15,23,42,0.9);
    border: 1px solid rgba(255,255,255,0.1);
    text-align: center;
    margin-top: 80px;
}

.logo { font-size: 65px; }

.title {
    font-size: 45px;
    font-weight: 900;
    background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle { color: #94a3b8; font-size: 17px; }

.hero {
    padding: 35px 40px;
    border-radius: 25px;
    background: rgba(15,23,42,0.8);
    border: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 25px;
}

.hero h1 { font-size: 40px; font-weight: 900; margin-bottom: 6px; }
.hero p { color: #94a3b8; font-size: 16px; margin: 2px 0; }

.form-card {
    padding: 30px 35px;
    border-radius: 25px;
    background: rgba(15,23,42,0.75);
    border: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 20px;
}

.result-card {
    padding: 45px;
    margin-top: 20px;
    border-radius: 30px;
    text-align: center;
    background: linear-gradient(135deg, rgba(14,165,233,0.15), rgba(99,102,241,0.20));
    border: 2px solid rgba(56,189,248,0.35);
    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
}

.result-title { color: #94a3b8; font-size: 20px; font-weight: 700; }
.result-price { color: #38bdf8; font-size: 55px; font-weight: 900; margin: 15px; }

.section-title { font-size: 28px; font-weight: 800; margin-top: 25px; margin-bottom: 10px; }

.info-card {
    padding: 20px;
    border-radius: 20px;
    background: rgba(15,23,42,0.75);
    border: 1px solid rgba(255,255,255,0.08);
    text-align: center;
}

.step-label {
    text-align:center;
    padding:14px;
    font-size:17px;
    font-weight:700;
    color:#38bdf8;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# 1. LOGIN PAGE
# ============================================================

if not st.session_state.logged_in:

    st.markdown("""
    <div class="login-card">
        <div class="logo">🏠</div>
        <div class="title">HouseAI</div>
        <div class="subtitle">Smart House Price Prediction</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    c1, c2, c3 = st.columns([1, 2, 1])

    with c2:

        email = st.text_input(
            "📧 Email",
            placeholder="Enter your email",
            key="email_login"
        )

        password = st.text_input(
            "🔐 Password",
            type="password",
            placeholder="Enter your password",
            key="password_login"
        )

        if st.button("🚀 LOGIN", use_container_width=True, key="login"):

            if email.strip().lower() == USER_EMAIL.lower() and password == USER_PASSWORD:
                st.session_state.logged_in = True
                st.success("✅ Login successful!")
                time.sleep(0.5)
                st.rerun()
            else:
                st.error("❌ Invalid email or password.")

    st.stop()

# ============================================================
# 2. DASHBOARD HEADER
# ============================================================

header1, header2 = st.columns([6, 1])

with header1:
    st.markdown("## 🏠 HouseAI Dashboard")

with header2:
    if st.button("🚪 Logout", key="logout"):
        st.session_state.logged_in = False
        st.rerun()

st.markdown("""
<div class="hero">
    <h1>👋 Welcome to HouseAI</h1>
    <p>Predict the estimated price of a house using your trained XGBoost model.</p>
    <p>🤖 <b>Model:</b> XGBoost Regressor &nbsp;|&nbsp; 📊 <b>Features:</b> Area, Bedrooms, Main Road, Parking, Preferred Area</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 3. INPUT FORM
# ============================================================

st.markdown('<div class="section-title">🏠 Enter Property Details</div>', unsafe_allow_html=True)

st.markdown('<div class="form-card">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:

    area = st.number_input(
        "📐 Area (sq ft)",
        min_value=100, max_value=50000, value=1500, step=50,
        key="prediction_area"
    )

    bedrooms = st.number_input(
        "🛏️ Bedrooms",
        min_value=1, max_value=20, value=3, step=1,
        key="prediction_bedrooms"
    )

    mainroad = st.selectbox(
        "🛣️ Main Road Access",
        ["Yes", "No"],
        key="prediction_mainroad"
    )

with col2:

    parking = st.number_input(
        "🚗 Parking Spaces",
        min_value=0, max_value=10, value=1, step=1,
        key="prediction_parking"
    )

    prefarea = st.selectbox(
        "📍 Preferred Area",
        ["Yes", "No"],
        key="prediction_prefarea"
    )

st.markdown('</div>', unsafe_allow_html=True)

# ============================================================
# 4. PREDICT BUTTON
# ============================================================

if st.button("🔮 PREDICT HOUSE PRICE", use_container_width=True, key="prediction_button"):

    mainroad_value = 1 if mainroad == "Yes" else 0
    prefarea_value = 1 if prefarea == "Yes" else 0

    # Column order matches model.feature_names_in_ exactly
    input_data = pd.DataFrame({
        "area": [area],
        "bedrooms": [bedrooms],
        "mainroad": [mainroad_value],
        "parking": [parking],
        "prefarea": [prefarea_value]
    })

    # --------------------------------------------------------
    # ANIMATION (matches the actual XGBoost pipeline stages)
    # --------------------------------------------------------

    progress = st.progress(0)
    status = st.empty()

    steps = [
        ("🔍 Reading property details...", 15),
        ("📊 Encoding categorical features (road, area)...", 35),
        ("🌳 Building gradient-boosted decision trees...", 60),
        ("🧠 Aggregating 100 tree predictions...", 85),
        ("💰 Finalizing price estimate...", 100),
    ]

    for step_text, pct in steps:
        status.markdown(f'<div class="step-label">{step_text}</div>', unsafe_allow_html=True)
        progress.progress(pct)
        time.sleep(0.35)

    # --------------------------------------------------------
    # ACTUAL MODEL PREDICTION (mandatory real output)
    # --------------------------------------------------------

    try:
        prediction = model.predict(input_data)
        predicted_price = float(np.asarray(prediction).flatten()[0])

        progress.empty()
        status.empty()

        # ====================================================
        # RESULT CARD
        # ====================================================

        st.markdown(f"""
        <div class="result-card">
            <div class="result-title">💰 PREDICTED HOUSE PRICE</div>
            <div class="result-price">₹ {predicted_price:,.2f}</div>
            <p style="color:#94a3b8;">Generated by model.pkl (XGBoost Regressor)</p>
        </div>
        """, unsafe_allow_html=True)

        st.balloons()

        # ====================================================
        # PREDICTION SUMMARY (input features used)
        # ====================================================

        st.markdown('<div class="section-title">📊 Prediction Summary</div>', unsafe_allow_html=True)
        st.write("Feature values sent to the model:")

        s1, s2, s3, s4, s5 = st.columns(5)
        with s1: st.metric("📐 Area", f"{area:,} sq ft")
        with s2: st.metric("🛏️ Bedrooms", bedrooms)
        with s3: st.metric("🛣️ Main Road", mainroad)
        with s4: st.metric("🚗 Parking", parking)
        with s5: st.metric("📍 Preferred", prefarea)

        with st.expander("🔢 View Raw Model Output & Input Data"):
            st.write("Raw predicted value (float):")
            st.code(str(predicted_price))
            st.write("Exact DataFrame passed to model.predict():")
            st.dataframe(input_data, use_container_width=True)

        # ====================================================
        # SESSION HISTORY
        # ====================================================

        st.session_state.history.insert(0, {
            "Area": area,
            "Bedrooms": bedrooms,
            "Main Road": mainroad,
            "Parking": parking,
            "Preferred Area": prefarea,
            "Predicted Price (₹)": round(predicted_price, 2)
        })

        # ====================================================
        # DOWNLOAD RESULT
        # ====================================================

        result = pd.DataFrame({
            "Area": [area],
            "Bedrooms": [bedrooms],
            "Main Road": [mainroad],
            "Parking": [parking],
            "Preferred Area": [prefarea],
            "Predicted House Price": [predicted_price]
        })

        csv = result.to_csv(index=False)

        st.download_button(
            "📥 Download This Prediction",
            data=csv,
            file_name="house_price_prediction.csv",
            mime="text/csv",
            use_container_width=True,
            key="download_prediction"
        )

    except Exception as e:
        progress.empty()
        status.empty()
        st.error("❌ Prediction error")
        st.code(str(e))

# ============================================================
# 5. PREDICTION HISTORY (this session)
# ============================================================

if st.session_state.history:
    st.markdown('<div class="section-title">🕘 This Session\'s Predictions</div>', unsafe_allow_html=True)
    st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)

# ============================================================
# 6. MODEL INFORMATION
# ============================================================

st.markdown('<div class="section-title">🧠 How HouseAI Works</div>', unsafe_allow_html=True)

info1, info2, info3 = st.columns(3)

with info1:
    st.markdown("""
    <div class="info-card">
        <h2>📥</h2>
        <h3>Input</h3>
        <p>House property information is entered by the user.</p>
    </div>
    """, unsafe_allow_html=True)

with info2:
    st.markdown("""
    <div class="info-card">
        <h2>🌳</h2>
        <h3>XGBoost</h3>
        <p>100 gradient-boosted decision trees process the 5 input features.</p>
    </div>
    """, unsafe_allow_html=True)

with info3:
    st.markdown("""
    <div class="info-card">
        <h2>💰</h2>
        <h3>Prediction</h3>
        <p>The model returns the estimated house price instantly.</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div style="text-align:center; color:#64748b; padding:40px;">
🏠 HouseAI<br>
House Price Prediction using Machine Learning<br><br>
Python • Pandas • XGBoost • Streamlit
</div>
""", unsafe_allow_html=True)