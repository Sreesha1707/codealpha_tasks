
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MediPredict | Multi-Disease Prediction",
    page_icon="💚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "selected_disease" not in st.session_state:
    st.session_state.selected_disease = None


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: #FBFAF6;
    color: #173B4A;
}

/* Hide Streamlit sidebar */
[data-testid="stSidebar"] {
    display: none;
}

/* Main page spacing */
.block-container {
    max-width: 1450px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* Header */
.brand {
    font-family: Georgia, serif;
    font-size: 30px;
    font-weight: bold;
    color: #173B4A;
}

.brand span {
    color: #399B87;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #F5F3EA, #E8F4EE);
    border-radius: 28px;
    padding: 38px 35px;
    min-height: 340px;
    border: 1px solid #E4EAE1;
}

.hero-tag {
    display: inline-block;
    background: #DDEEE6;
    color: #397D70;
    padding: 9px 17px;
    border-radius: 25px;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 1px;
}

.hero-title {
    font-family: Georgia, serif;
    font-size: clamp(38px, 5vw, 65px);
    font-weight: bold;
    line-height: 1.1;
    color: #183A49;
    margin-top: 22px;
    margin-bottom: 12px;
}

.hero-title span {
    color: #3C9B87;
}

.hero-heading {
    font-family: Georgia, serif;
    font-size: clamp(21px, 2.5vw, 29px);
    font-style: italic;
    font-weight: bold;
    color: #397F70;
    margin-bottom: 15px;
}

.hero-description {
    font-size: 17px;
    line-height: 1.8;
    color: #53656A;
}

/* Hero illustration */
.hero-art {
    background: linear-gradient(145deg, #E0F0E8, #F5F0E8);
    border-radius: 28px;
    min-height: 340px;
    display: flex;
    justify-content: center;
    align-items: center;
    flex-direction: column;
    padding: 20px;
}

.shield {
    animation: shield-float 3s ease-in-out infinite;
}

@keyframes shield-float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}

/* Disease section */
.section-heading {
    font-family: Georgia, serif;
    font-size: 30px;
    color: #173B4A;
    font-weight: bold;
    margin-top: 35px;
    margin-bottom: 8px;
}

.section-description {
    color: #697B7B;
    font-size: 15px;
    margin-bottom: 20px;
}

/* Disease cards */
.disease-card {
    border-radius: 23px;
    min-height: 215px;
    padding: 22px 12px;
    text-align: center;
    border: 1px solid;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.heart-card {
    background: #FFF0ED;
    border-color: #F2C8C1;
}

.diabetes-card {
    background: #EDF5EF;
    border-color: #C7DFD0;
}

.cancer-card {
    background: #F4EEF7;
    border-color: #DCCBE8;
}

.disease-card h3 {
    color: #173B4A;
    font-size: 21px;
    margin-top: 10px;
    margin-bottom: 6px;
}

.disease-card p {
    color: #617174;
    font-size: 14px;
}

/* Animated disease graphics */
.disease-icon {
    width: 65px;
    height: 65px;
}

.heart-beat {
    transform-origin: center;
    animation: heartbeat 1.2s ease-in-out infinite;
}

@keyframes heartbeat {
    0%, 100% { transform: scale(1); }
    15% { transform: scale(1.12); }
    30% { transform: scale(1); }
    45% { transform: scale(1.10); }
}

.drop-pop {
    transform-origin: center;
    animation: drop-pop 1.6s ease-in-out infinite;
}

@keyframes drop-pop {
    0%, 100% { transform: translateY(0) scale(1); }
    50% { transform: translateY(-5px) scale(1.08); }
}

.ribbon-pop {
    transform-origin: center;
    animation: ribbon-pop 1.6s ease-in-out infinite;
}

@keyframes ribbon-pop {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.09); }
}

/* Selection buttons */
div.stButton > button {
    width: 100%;
    min-height: 48px;
    border-radius: 25px;
    border: 1px solid #D4E6DD;
    background: #E5F0E9;
    color: #285F59;
    font-weight: 600;
    transition: all 0.25s ease;
}

div.stButton > button:hover {
    background: #CFE6DA;
    color: #174E48;
    border-color: #83BBA8;
    transform: translateY(-2px);
}

/* Patient information */
.patient-box {
    background: #F1F7F4;
    border: 1px solid #D4E7DD;
    border-radius: 22px;
    padding: 25px;
    margin-top: 25px;
}

.patient-heading {
    color: #185C55;
    font-family: Georgia, serif;
    font-size: 28px;
    font-weight: bold;
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* Prediction button */
.predict-button div.stButton > button {
    background: #398F7E;
    color: white;
    border: none;
    font-size: 17px;
}

.predict-button div.stButton > button:hover {
    background: #267968;
    color: white;
}

/* Footer */
.footer {
    text-align: center;
    color: #78908A;
    font-size: 13px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# TOP BRANDING
# --------------------------------------------------

top_left, top_right = st.columns([2, 1])

with top_left:
    st.markdown("""
    <div class="brand">
        ♥ Medi<span>Predict</span>
    </div>
    """, unsafe_allow_html=True)

with top_right:
    st.markdown("""
    <div style="text-align:right; color:#397F70;
                padding-top:10px; font-size:15px;">
        Predict &nbsp; • &nbsp; Prevent &nbsp; • &nbsp; Live Healthy
    </div>
    """, unsafe_allow_html=True)


st.markdown("<br>", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

hero_left, hero_right = st.columns([1.15, 0.85], gap="large")

with hero_left:
    st.markdown("""
    <div class="hero">

        <div class="hero-tag">
            ✦ &nbsp; AI-POWERED HEALTH PREDICTION
        </div>

        <div class="hero-title">
            Medi<span>Predict</span>
        </div>

        <div class="hero-heading">
            Smarter Insights. Healthier Tomorrow.
        </div>

        <div class="hero-description">
            An intelligent machine learning tool to predict
            heart disease, diabetes and breast cancer —
            for a healthier, longer life.
        </div>

        <br>

        <div style="color:#598A7E;font-weight:600;">
            03 Screening Areas &nbsp; • &nbsp; 04 ML Algorithms
        </div>

    </div>
    """, unsafe_allow_html=True)


with hero_right:
    st.markdown("""
    <div class="hero-art">

        <svg class="shield" width="230" height="210"
             viewBox="0 0 220 190">

            <circle cx="110" cy="92" r="77"
                    fill="#D2E9DF"/>

            <path d="M110 15 L175 42 V90
                     C175 132 140 163 110 178
                     C80 163 45 132 45 90 V42 Z"
                  fill="#64B6A3"
                  stroke="#2F8F7D"
                  stroke-width="4"/>

            <path d="M110 47 V130 M76 88 H144"
                  stroke="white"
                  stroke-width="13"
                  stroke-linecap="round"/>

            <path d="M18 100 H45 L60 80
                     L75 119 L90 92 H110"
                  fill="none"
                  stroke="#258D7B"
                  stroke-width="4"
                  stroke-linejoin="round"/>

        </svg>

        <h3 style="color:#285F59;
                   font-family:Georgia,serif;">
            Intelligent Healthcare
        </h3>

        <p style="color:#54736D;text-align:center;">
            Technology supporting better health awareness
        </p>

    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# DISEASE SELECTION
# --------------------------------------------------

st.markdown("""
<div class="section-heading">
    Choose Your Screening Area
</div>

<div class="section-description">
    Select a prediction area to begin your health screening.
</div>
""", unsafe_allow_html=True)


col1, col2, col3 = st.columns(3, gap="medium")


# HEART DISEASE CARD

with col1:

    st.markdown("""
    <div class="disease-card heart-card">

        <svg class="disease-icon" viewBox="0 0 100 100">
            <g class="heart-beat">
                <path d="M50 85 C40 72 10 52 10 32
                         C10 5 43 5 50 27
                         C57 5 90 5 90 32
                         C90 52 60 72 50 85Z"
                      fill="#EF5963"/>

                <path d="M17 46 H35 L43 34
                         L52 57 L61 42
                         L68 46 H84"
                      fill="none"
                      stroke="white"
                      stroke-width="4"/>
            </g>
        </svg>

        <h3>Heart Disease</h3>

        <p>Predict risk based on vital<br>health parameters.</p>

    </div>
    """, unsafe_allow_html=True)

    if st.button("Select Heart Disease →", key="heart"):
        st.session_state.selected_disease = "Heart Disease"
        st.rerun()


# DIABETES CARD

with col2:

    st.markdown("""
    <div class="disease-card diabetes-card">

        <svg class="disease-icon" viewBox="0 0 100 100">
            <g class="drop-pop">
                <path d="M50 5 C38 27 15 48 15 67
                         A35 35 0 0 0 85 67
                         C85 48 62 27 50 5Z"
                      fill="#2696E8"/>

                <rect x="37" y="47" width="26"
                      height="19" rx="4"
                      fill="white"/>

                <path d="M50 66 V78"
                      stroke="white"
                      stroke-width="5"/>
            </g>
        </svg>

        <h3>Diabetes</h3>

        <p>Analyze health indicators and<br>predict diabetes risk.</p>

    </div>
    """, unsafe_allow_html=True)

    if st.button("Select Diabetes →", key="diabetes"):
        st.session_state.selected_disease = "Diabetes"
        st.rerun()


# BREAST CANCER CARD

with col3:

    st.markdown("""
    <div class="disease-card cancer-card">

        <svg class="disease-icon" viewBox="0 0 100 100">
            <g class="ribbon-pop"
               fill="none"
               stroke="#963FD0"
               stroke-width="13"
               stroke-linejoin="round">

                <path d="M35 18 C35 0 65 0 65 18
                         C65 39 35 48 35 65
                         L25 90"/>

                <path d="M65 18 C65 39 35 48 35 65
                         L70 90"/>

            </g>
        </svg>

        <h3>Breast Cancer</h3>

        <p>Predict risk using key<br>tumour measurements.</p>

    </div>
    """, unsafe_allow_html=True)

    if st.button("Select Breast Cancer →", key="cancer"):
        st.session_state.selected_disease = "Breast Cancer"
        st.rerun()


# --------------------------------------------------
# PATIENT INFORMATION SECTION
# --------------------------------------------------

if st.session_state.selected_disease:

    st.markdown("---")

    st.markdown("""
    <div class="patient-box">
        <div class="patient-heading">
            Patient Information
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write(
        f"Enter the required details for "
        f"**{st.session_state.selected_disease}** prediction."
    )

    st.info(
        "Your selected screening area is ready. "
        "The relevant patient input fields will be added next."
    )

    if st.button("← Change Screening Area"):
        st.session_state.selected_disease = None
        st.rerun()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    MediPredict | Multi-Disease Prediction System
    <br>
    For educational and research purposes only.
    Not a substitute for professional medical advice.
</div>
""", unsafe_allow_html=True)
