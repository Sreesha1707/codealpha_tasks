
import streamlit as st
import textwrap 
import pandas as pd
import joblib
# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="MediPredict | Multi-Disease Prediction",
    page_icon="🧡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

def render_html(content):
    import textwrap

    # Remove common indentation
    content = textwrap.dedent(content)

    # Remove blank lines that can break HTML rendering
    content = "\n".join(
        line for line in content.splitlines()
        if line.strip()
    )

    # Render HTML and SVG correctly
    st.markdown(content, unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "selected_disease" not in st.session_state:
    st.session_state.selected_disease = None

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
render_html("""
<style>
:root {
    --cream: #FFFCF6;
    --peach: #FFF0E2;
    --peach-deep: #FFE2CC;
    --orange: #F47721;
    --orange-dark: #C65317;
    --navy: #203B49;
    --muted: #64747A;
}

.stApp {
    background: var(--cream);
    color: var(--navy);
}

[data-testid="stSidebar"] {
    display: none;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.2rem;
    padding-bottom: 2.5rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* BRANDING */

.brand {
    font-family: Georgia, serif;
    font-size: 34px;
    line-height: 1.2;
    font-weight: 700;
    color: var(--navy);
}

.brand .accent {
    color: var(--orange);
}

.brand-mark {
    color: var(--orange);
}

.top-pill {
    display: inline-block;
    float: right;
    margin-top: 4px;
    padding: 10px 18px;
    border: 1px solid #F7C69F;
    border-radius: 28px;
    background: #FFF3E8;
    color: #9B451C;
    font-size: 14px;
    font-weight: 650;
}

.top-rule {
    height: 1px;
    background: #EADCCF;
    margin: 14px 0 16px 0;
}

/* HERO SECTION */

.hero {
    min-height: 365px;
    box-sizing: border-box;
    border: 1px solid #F6D4B9;
    border-radius: 28px;
    padding: 36px 38px 30px 38px;
    background:
        radial-gradient(circle at 92% 4%, rgba(255, 210, 174, .55) 0 18%, transparent 18.2%),
        linear-gradient(125deg, #FFF5E9 0%, #FFE9D8 100%);
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    width: 210px;
    height: 210px;
    right: -85px;
    bottom: -120px;
    border-radius: 50%;
    background: rgba(255, 197, 151, .24);
}

.hero-tag {
    color: #C65B1E;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.hero-quote {
    font-family: Georgia, serif;
    color: var(--navy);
    font-size: clamp(35px, 4vw, 58px);
    font-weight: 700;
    line-height: 1.02;
    letter-spacing: -1.3px;
    margin: 0 0 18px 0;
}

.hero-quote .orange {
    color: #E96B1E;
}

.hero-description {
    color: #435963;
    font-family: Georgia, serif;
    font-size: 18px;
    line-height: 1.5;
    max-width: 570px;
    margin-bottom: 17px;
}

.hero-stats {
    display: inline-block;
    border: 1px solid #F3B985;
    border-radius: 30px;
    background: rgba(255, 252, 246, .86);
    color: #9E451A;
    padding: 9px 17px;
    font-size: 14px;
    font-weight: 700;
}

/* RIGHT HERO ILLUSTRATION */

.hero-art {
    min-height: 365px;
    box-sizing: border-box;
    border: 1px solid #F6D4B9;
    border-radius: 28px;
    background:
        radial-gradient(circle at 50% 46%, rgba(255,255,255,.95) 0 16%, transparent 16.5%),
        linear-gradient(145deg, #FFF4E9, #FFE4D0);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 20px;
    overflow: hidden;
}

.heart-float {
    transform-origin: center;
    animation: heartBeat 2.2s ease-in-out infinite;
}

@keyframes heartBeat {
    0%, 100% {
        transform: scale(1);
    }
    12% {
        transform: scale(1.045);
    }
    24% {
        transform: scale(1);
    }
    36% {
        transform: scale(1.03);
    }
}

.orbit {
    fill: none;
    stroke: #F3B17D;
    stroke-width: 2.2;
    opacity: .8;
}

.hero-art-caption {
    margin-top: 2px;
    color: #344F5B;
    font-family: Georgia, serif;
    font-size: 21px;
    font-weight: 700;
    font-style: italic;
    text-align: center;
}

/* SCREENING SECTION */

.section-heading {
    font-family: Georgia, serif;
    font-size: 31px;
    font-weight: 700;
    color: var(--navy);
    margin: 28px 0 4px 0;
}

.section-description {
    color: var(--muted);
    font-size: 15px;
    margin-bottom: 16px;
}

/* DISEASE CARDS */

.disease-card {
    min-height: 185px;
    box-sizing: border-box;
    border-radius: 22px;
    padding: 20px 16px;
    border: 1px solid;
    display: flex;
    align-items: center;
    gap: 15px;
}

.heart-card {
    background: #FFF0E9;
    border-color: #F7BCA8;
}

.diabetes-card {
    background: #FFF3E3;
    border-color: #F4C58E;
}

.cancer-card {
    background: #FFF0F0;
    border-color: #F2B9C0;
}

.disease-icon {
    width: 82px;
    min-width: 82px;
    height: 86px;
}

.disease-card h3 {
    color: var(--navy);
    font-family: Georgia, serif;
    font-size: 21px;
    line-height: 1.15;
    margin: 0 0 9px 0;
}

.disease-card p {
    color: #52646B;
    font-size: 14px;
    line-height: 1.5;
    margin: 0;
}

.heart-beat {
    transform-origin: center;
    animation: heartBeat 1.8s ease-in-out infinite;
}

.drop-pop {
    transform-origin: center;
    animation: gentlePop 2s ease-in-out infinite;
}

.ribbon-pop {
    transform-origin: center;
    animation: gentlePop 2.2s ease-in-out infinite;
}

@keyframes gentlePop {
    0%, 100% {
        transform: translateY(0) scale(1);
    }
    50% {
        transform: translateY(-4px) scale(1.035);
    }
}

/* SELECTION BUTTONS */

div.stButton > button {
    width: 100%;
    min-height: 48px;
    border-radius: 25px;
    border: 1px solid #F0782B;
    background: #F47721;
    color: #FFFFFF;
    font-weight: 700;
    transition: all .2s ease;
}

div.stButton > button:hover {
    background: #D95E18;
    border-color: #D95E18;
    color: #FFFFFF;
    transform: translateY(-2px);
}

div.stButton > button:focus {
    color: #FFFFFF;
    border-color: #B94D14;
    box-shadow: 0 0 0 2px rgba(244,119,33,.2);
}

/* PATIENT INFORMATION */

.patient-box {
    background: linear-gradient(120deg, #FFF2E5, #FFF9F1);
    border: 1px solid #F3D0B2;
    border-radius: 22px;
    padding: 24px;
    margin-top: 25px;
}

.patient-heading {
    color: var(--navy);
    font-family: Georgia, serif;
    font-size: 28px;
    font-weight: 700;
}

/* INPUTS */

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #8A8179;
    font-size: 13px;
    padding: 26px 10px 8px 10px;
}

@media (max-width: 900px) {
    .hero {
        padding: 28px 24px;
        min-height: auto;
    }

    .hero-art {
        min-height: 300px;
    }

    .disease-card {
        min-height: 165px;
    }

    .disease-icon {
        width: 78px;
        min-width: 78px;
    }
}
</style>
""")


# --------------------------------------------------
# TOP BRANDING
# --------------------------------------------------

top_left, top_right = st.columns([2, 1])

with top_left:
    render_html("""
    <div class="brand">
        <span class="brand-mark">♥</span>
        Medi<span class="accent">Predict</span>
    </div>
    """)

with top_right:
    render_html("""
    <div class="top-pill">
        ✦ &nbsp; AI-Powered Health Screening
    </div>
    """)

render_html(
    '<div class="top-rule"></div>',
    
)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

hero_left, hero_right = st.columns([1.15, 1], gap="small")

with hero_left:
    render_html("""
    <div class="hero">

        <div class="hero-tag">
            SMARTER HEALTH INSIGHTS
        </div>

        <div class="hero-quote">
            Detect Early.<br>
            Live Healthier,<br>
            <span class="orange">Together.</span>
        </div>

        <div class="hero-description">
            Explore machine-learning-based screening for heart disease,
            diabetes and breast cancer.
        </div>

        <div class="hero-stats">
            03 Screening Areas &nbsp; • &nbsp; 04 ML Algorithms
        </div>

    </div>
    """)


with hero_right:
    render_html("""
    <div class="hero-art">

        <svg width="100%" height="255" viewBox="0 0 460 255"
             role="img" aria-label="Orange heart with an ECG line">

            <ellipse class="orbit" cx="230" cy="126" rx="190" ry="70"
                     transform="rotate(-12 230 126)"/>

            <ellipse class="orbit" cx="230" cy="126" rx="160" ry="92"
                     transform="rotate(18 230 126)" opacity=".35"/>

            <g class="heart-float">

                <defs>
                    <linearGradient id="heartGradient"
                                    x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0%" stop-color="#FFB16E"/>
                        <stop offset="55%" stop-color="#F47721"/>
                        <stop offset="100%" stop-color="#D94F12"/>
                    </linearGradient>

                    <filter id="heartShadow"
                            x="-30%" y="-30%" width="160%" height="170%">
                        <feGaussianBlur stdDeviation="7"/>
                    </filter>
                </defs>

                <ellipse cx="230" cy="205" rx="75" ry="10"
                         fill="#D96A2A" opacity=".16"
                         filter="url(#heartShadow)"/>

                <path d="M230 194
                         C211 176 151 134 151 91
                         C151 45 207 32 230 72
                         C253 32 309 45 309 91
                         C309 134 249 176 230 194Z"
                      fill="url(#heartGradient)"
                      stroke="#E56B20"
                      stroke-width="2"/>

                <path d="M165 103 H199 L214 80 L231 133 L247 96
                         L260 104 H296"
                      fill="none"
                      stroke="#FFFDF8"
                      stroke-width="7"
                      stroke-linecap="round"
                      stroke-linejoin="round"/>

                <path d="M181 65 C194 52 211 57 220 70"
                      fill="none"
                      stroke="#FFD7B6"
                      stroke-width="5"
                      stroke-linecap="round"
                      opacity=".8"/>

            </g>

            <g fill="#F47721" opacity=".85">

                <path d="M75 62 h8 v-13 h8 v13 h13 v8 H91 v13 h-8 V70 H75z"/>

                <path d="M355 47 h8 V34 h8 v13 h13 v8 h-13 v13 h-8 V55 h-8z"/>

                <path d="M365 171 h8 v-13 h8 v13 h13 v8 h-13 v13 h-8 v-13 h-8z"/>

            </g>

            <g fill="#F7A66C" opacity=".75">
                <circle cx="107" cy="171" r="5"/>
                <circle cx="333" cy="91" r="4"/>
                <circle cx="125" cy="39" r="3"/>
            </g>

        </svg>

        <div class="hero-art-caption">
            Better Health. Brighter Future.
        </div>

    </div>
    """)


# --------------------------------------------------
# DISEASE SELECTION
# --------------------------------------------------

render_html("""
<div class="section-heading">
    Choose Your Screening Area
</div>

<div class="section-description">
    Select a prediction area to begin your health screening.
</div>
""")


col1, col2, col3 = st.columns(3, gap="medium")


# --------------------------------------------------
# HEART DISEASE CARD
# --------------------------------------------------

with col1:

    render_html("""
    <div class="disease-card heart-card">

        <svg class="disease-icon"
             viewBox="0 0 110 110"
             aria-hidden="true">

            <g class="heart-beat">

                <path d="M55 94 C43 80 12 58 12 35
                         C12 8 44 5 55 29
                         C66 5 98 8 98 35
                         C98 58 67 80 55 94Z"
                      fill="#E96B45"/>

                <path d="M18 51 H38 L47 37 L57 66 L68 46 H91"
                      fill="none"
                      stroke="#FFFDF8"
                      stroke-width="4"
                      stroke-linecap="round"
                      stroke-linejoin="round"/>

            </g>
        </svg>

        <div>
            <h3>Heart Disease</h3>
            <p>
                Heart-related measurements including age,
                blood pressure, cholesterol and heart rate.
            </p>
        </div>

    </div>
    """)

    if st.button("Select this area", key="heart"):
        st.session_state.selected_disease = "Heart Disease"
        st.rerun()


# --------------------------------------------------
# DIABETES CARD
# --------------------------------------------------

with col2:

    render_html("""
    <div class="disease-card diabetes-card">

       
<svg class="disease-icon" viewBox="0 0 110 110" aria-hidden="true">
    <rect x="25" y="12" width="60" height="86"
          rx="12" fill="#E98A38"/>
    <rect x="34" y="23" width="42" height="31"
          rx="5" fill="#FFF8EF"/>
    <text x="55" y="44" text-anchor="middle"
          font-size="15" font-weight="bold"
          fill="#C96A20">120</text>
    <circle cx="55" cy="75" r="10" fill="#FFF8EF"/>
    <path d="M55 69 V81 M49 75 H61"
          stroke="#E98A38" stroke-width="3"
          stroke-linecap="round"/>
</svg>


        <div>
            <h3>Diabetes</h3>
            <p>
                Review glucose, blood pressure and other
                health indicators from the diabetes dataset.
            </p>
        </div>

    </div>
    """)

    if st.button("Select this area", key="diabetes"):
        st.session_state.selected_disease = "Diabetes"
        st.rerun()


# --------------------------------------------------
# BREAST CANCER CARD
# --------------------------------------------------

with col3:

    render_html("""
    <div class="disease-card cancer-card">

       
<svg class="disease-icon" viewBox="0 0 110 110" aria-hidden="true">
    <circle cx="55" cy="55" r="30" fill="#F2B9C0"/>
    <circle cx="42" cy="42" r="10" fill="#D96B78"/>
    <circle cx="65" cy="40" r="9" fill="#E88C98"/>
    <circle cx="55" cy="62" r="11" fill="#D96B78"/>
    <circle cx="73" cy="65" r="7" fill="#E88C98"/>
    <circle cx="36" cy="68" r="7" fill="#E88C98"/>
    <circle cx="55" cy="53" r="4" fill="#FFF0F0"/>
</svg>

        <div>
            <h3>Breast Cancer</h3>
            <p>
                Review cell measurements such as radius,
                texture, perimeter and area.
            </p>
        </div>

    </div>
    """)

    if st.button("Select this area", key="cancer"):
        st.session_state.selected_disease = "Breast Cancer"
        st.rerun()

        # --------------------------------------------------
# PATIENT INFORMATION SECTION
# --------------------------------------------------

def load_prediction_model(model_path):
    return joblib.load(model_path)


def numeric_input(label, key, is_float=False):
    if is_float:
        return st.number_input(
            label,
            value=None,
            step=0.1,
            format="%.2f",
            key=key
        )

    return st.number_input(
        label,
        value=None,
        step=1,
        key=key
    )


def show_prediction(model, patient_data, positive_message, negative_message):
    prediction = model.predict(patient_data)[0]

    st.divider()

    if int(prediction) == 1:
        st.warning(positive_message)
    else:
        st.success(negative_message)

    st.caption(
        "This is an educational machine-learning prediction, "
        "not a medical diagnosis. Please consult a qualified healthcare professional."
    )


if st.session_state.selected_disease:

    disease = st.session_state.selected_disease

    render_html("""
    <div class="patient-box">
        <div class="patient-heading">Patient Information</div>
    </div>
    """)

    st.write(f"Enter the required details for **{disease}** prediction.")

    # --------------------------------------------------
    # HEART DISEASE FORM
    # --------------------------------------------------

    if disease == "Heart Disease":

        with st.form("heart_prediction_form"):

            st.subheader("Basic Information")
            c1, c2 = st.columns(2)

            with c1:
                age = numeric_input("Age", "heart_age")

            with c2:
                sex_label = st.selectbox(
                    "Sex",
                    ["Female", "Male"],
                    index=None,
                    placeholder="Select sex",
                    key="heart_sex"
                )

            st.subheader("Heart Measurements")
            c1, c2 = st.columns(2)

            with c1:
                trestbps = numeric_input(
                    "Resting Blood Pressure (mm Hg)", "heart_trestbps"
                )
                chol = numeric_input(
                    "Serum Cholesterol (mg/dl)", "heart_chol"
                )
                thalach = numeric_input(
                    "Maximum Heart Rate Achieved", "heart_thalach"
                )
                oldpeak = numeric_input(
                    "ST Depression (Oldpeak)", "heart_oldpeak", True
                )

            with c2:
                cp_label = st.selectbox(
                    "Chest Pain Type",
                    [
                        "Typical angina",
                        "Atypical angina",
                        "Non-anginal pain",
                        "Asymptomatic"
                    ],
                    index=None,
                    placeholder="Select chest pain type",
                    key="heart_cp"
                )

                fbs_label = st.selectbox(
                    "Fasting Blood Sugar above 120 mg/dl?",
                    ["No", "Yes"],
                    index=None,
                    placeholder="Select",
                    key="heart_fbs"
                )

                restecg_label = st.selectbox(
                    "Resting ECG Result",
                    [
                        "Normal",
                        "ST-T wave abnormality",
                        "Left ventricular hypertrophy"
                    ],
                    index=None,
                    placeholder="Select ECG result",
                    key="heart_restecg"
                )

                exang_label = st.selectbox(
                    "Exercise-induced Angina?",
                    ["No", "Yes"],
                    index=None,
                    placeholder="Select",
                    key="heart_exang"
                )

            st.subheader("Additional Measurements")
            c1, c2, c3 = st.columns(3)

            with c1:
                slope_label = st.selectbox(
                    "Slope of ST Segment",
                    ["Upsloping", "Flat", "Downsloping"],
                    index=None,
                    placeholder="Select slope",
                    key="heart_slope"
                )

            with c2:
                ca = st.selectbox(
                    "Number of Major Vessels (0–3)",
                    [0, 1, 2, 3],
                    index=None,
                    placeholder="Select number",
                    key="heart_ca"
                )

            with c3:
                thal_label = st.selectbox(
                    "Thalassemia",
                    ["Normal", "Fixed defect", "Reversible defect"],
                    index=None,
                    placeholder="Select",
                    key="heart_thal"
                )

            submitted = st.form_submit_button(
                "Predict Heart Disease",
                use_container_width=True
            )

        if submitted:
            values = [
                age, sex_label, cp_label, trestbps, chol,
                fbs_label, restecg_label, thalach, exang_label,
                oldpeak, slope_label, ca, thal_label
            ]

            if any(value is None for value in values):
                st.error("Please fill in all the fields before predicting.")
            else:
                sex = {"Female": 0, "Male": 1}[sex_label]

                cp = {
                    "Typical angina": 1,
                    "Atypical angina": 2,
                    "Non-anginal pain": 3,
                    "Asymptomatic": 4
                }[cp_label]

                fbs = {"No": 0, "Yes": 1}[fbs_label]

                restecg = {
                    "Normal": 0,
                    "ST-T wave abnormality": 1,
                    "Left ventricular hypertrophy": 2
                }[restecg_label]

                exang = {"No": 0, "Yes": 1}[exang_label]

                slope = {
                    "Upsloping": 1,
                    "Flat": 2,
                    "Downsloping": 3
                }[slope_label]

                thal = {
                    "Normal": 3,
                    "Fixed defect": 6,
                    "Reversible defect": 7
                }[thal_label]

                heart_columns = [
                    "age", "sex", "cp", "trestbps", "chol",
                    "fbs", "restecg", "thalach", "exang",
                    "oldpeak", "slope", "ca", "thal"
                ]

                patient = pd.DataFrame([[
                    age, sex, cp, trestbps, chol,
                    fbs, restecg, thalach, exang,
                    oldpeak, slope, ca, thal
                ]], columns=heart_columns)

                try:
                    model = load_prediction_model(
                        "models/heart/Random_Forest.pkl"
                    )

                    show_prediction(
                        model,
                        patient,
                        "The model indicates a possible presence of heart disease risk factors.",
                        "The model does not indicate heart disease in this screening prediction."
                    )

                except Exception as e:
                    st.error(f"Prediction error: {e}")

    # --------------------------------------------------
    # DIABETES FORM
    # --------------------------------------------------

    elif disease == "Diabetes":

        with st.form("diabetes_prediction_form"):

            st.subheader("Patient Measurements")

            c1, c2 = st.columns(2)

            with c1:
                pregnancies = numeric_input("Pregnancies", "diabetes_pregnancies")
                glucose = numeric_input("Glucose", "diabetes_glucose")
                blood_pressure = numeric_input(
                    "Blood Pressure", "diabetes_bp"
                )
                skin_thickness = numeric_input(
                    "Skin Thickness", "diabetes_skin"
                )

            with c2:
                insulin = numeric_input("Insulin", "diabetes_insulin")
                bmi = numeric_input("BMI", "diabetes_bmi", True)
                pedigree = numeric_input(
                    "Diabetes Pedigree Function",
                    "diabetes_pedigree",
                    True
                )
                age = numeric_input("Age", "diabetes_age")

            submitted = st.form_submit_button(
                "Predict Diabetes",
                use_container_width=True
            )

        if submitted:
            values = [
                pregnancies, glucose, blood_pressure, skin_thickness,
                insulin, bmi, pedigree, age
            ]

            if any(value is None for value in values):
                st.error("Please fill in all the fields before predicting.")
            else:
                diabetes_columns = [
                    "Pregnancies", "Glucose", "BloodPressure",
                    "SkinThickness", "Insulin", "BMI",
                    "DiabetesPedigreeFunction", "Age"
                ]

                patient = pd.DataFrame([values], columns=diabetes_columns)

                try:
                    model = load_prediction_model(
                        "models/diabetes/Random_Forest.pkl"
                    )

                    show_prediction(
                        model,
                        patient,
                        "The model indicates a possible diabetes risk.",
                        "The model does not indicate diabetes in this screening prediction."
                    )

                except Exception as e:
                    st.error(f"Prediction error: {e}")

    # --------------------------------------------------
    # BREAST CANCER FORM
    # --------------------------------------------------

    elif disease == "Breast Cancer":

        breast_features = [
            "radius_mean",
            "texture_mean",
            "perimeter_mean",
            "area_mean",
            "smoothness_mean",
            "compactness_mean",
            "concavity_mean",
            "concave_points_mean",
            "symmetry_mean",
            "fractal_dimension_mean",
            "radius_se",
            "texture_se",
            "perimeter_se",
            "area_se",
            "smoothness_se",
            "compactness_se",
            "concavity_se",
            "concave_points_se",
            "symmetry_se",
            "fractal_dimension_se",
            "radius_worst",
            "texture_worst",
            "perimeter_worst",
            "area_worst",
            "smoothness_worst",
            "compactness_worst",
            "concavity_worst",
            "concave_points_worst",
            "symmetry_worst",
            "fractal_dimension_worst"
        ]

        with st.form("breast_cancer_prediction_form"):

            st.subheader("Cell Measurement Details")
            st.write(
                "Enter all 30 measurements from the breast cell analysis report."
            )

            breast_values = {}

            input_columns = st.columns(3)

            for i, feature in enumerate(breast_features):
                with input_columns[i % 3]:
                    label = feature.replace("_", " ").title()

                    breast_values[feature] = numeric_input(
                        label,
                        f"breast_{feature}",
                        True
                    )

            submitted = st.form_submit_button(
                "Predict Breast Cancer",
                use_container_width=True
            )

        if submitted:
            if any(value is None for value in breast_values.values()):
                st.error("Please fill in all 30 fields before predicting.")
            else:
                patient = pd.DataFrame(
                    [[breast_values[name] for name in breast_features]],
                    columns=breast_features
                )

                try:
                    model = load_prediction_model(
                        "models/breast_cancer/Logistic_Regression.pkl"
                    )

                    show_prediction(
                        model,
                        patient,
                        "The model predicts a malignant classification. Please consult a qualified healthcare professional for proper evaluation.",
                        "The model predicts a benign classification. This result does not replace professional medical evaluation."
                    )

                except Exception as e:
                    st.error(f"Prediction error: {e}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

render_html("""
<div class="footer">

    MediPredict | Multi-Disease Prediction System<br>

    For educational and research purposes only.
    Not a substitute for professional medical advice.

</div>
""")
