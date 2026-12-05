
import streamlit as st
import pandas as pd
import joblib
import os

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CardioCheck | Heart Health",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LAVENDER THEME + VISIBILITY FIX ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], p, label, span, div {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F7F4FC;
    color: #211B2B !important;
}

[data-testid="stAppViewContainer"] {
    background: #F7F4FC;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding: 2rem 3rem 3rem;
    max-width: 1500px;
}

/* GLOBAL TEXT VISIBILITY */
.stApp p,
.stApp label,
.stApp span,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp [data-testid="stMarkdownContainer"] {
    color: #211B2B;
}

.stApp h1, .stApp h2, .stApp h3 {
    font-weight: 800;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #EDE5F8;
    border-right: 1px solid #D8C9EC;
}

[data-testid="stSidebar"] * {
    color: #292033 !important;
}

[data-testid="stSidebar"] .stButton button {
    background: #FFFFFF;
    color: #503879 !important;
    border: 1px solid #D9C9EF;
    text-align: left;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #DCCCF2;
    border: 1px solid #A88ACD;
}

/* BRAND */
.brand {
    color: #56377F !important;
    font-size: 27px;
    font-weight: 800;
}

.brand-sub {
    color: #62536F !important;
    font-size: 11px;
    letter-spacing: 2px;
}

/* HERO */
.hero {
    background: linear-gradient(120deg, #7656A8, #A58BCF);
    padding: 32px;
    border-radius: 22px;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(85, 57, 125, 0.13);
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #FFFFFF !important;
    font-size: 15px;
    margin: 0;
}

/* HEADINGS */
.section-title {
    color: #352344 !important;
    font-size: 23px;
    font-weight: 800;
    margin: 22px 0 16px;
}

/* CARDS */
.info-card {
    background: #FFFFFF;
    padding: 23px;
    border: 1px solid #E4D9F0;
    border-radius: 18px;
    box-shadow: 0 4px 15px rgba(83, 59, 123, 0.06);
    margin-bottom: 15px;
    min-height: 150px;
}

.info-card h3 {
    color: #503879 !important;
}

.info-card p {
    color: #40394A !important;
    line-height: 1.7;
}

.info-label {
    color: #62536F !important;
    font-size: 13px;
}

.info-value {
    color: #56377F !important;
    font-size: 25px;
    font-weight: 800;
}

.info-caption {
    color: #655B70 !important;
    font-size: 12px;
}

/* BUTTONS */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(110deg, #7656A8, #9273BF);
    color: #FFFFFF !important;
    border: none;
    border-radius: 12px;
    min-height: 46px;
    font-weight: 700;
    padding: 10px 18px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #56377F;
    color: #FFFFFF !important;
    border: none;
}


/* INPUT BOX TEXT - WHITE */

.stApp div[data-baseweb="select"] > div {
    background-color: #302D33 !important;
    border-radius: 10px;
}

.stApp div[data-baseweb="select"] *,
.stApp div[data-baseweb="select"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stApp [data-testid="stNumberInput"] input {
    background-color: #302D33 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stApp [data-testid="stNumberInput"] button {
    background-color: #302D33 !important;
    color: #FFFFFF !important;
}

/* DROPDOWN OPTIONS */

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="popover"] ul {
    background-color: #302D33 !important;
}

[data-baseweb="popover"] li,
[data-baseweb="menu"] li {
    color: #FFFFFF !important;
}

/* KEEP INPUT LABELS DARK */

.stApp .stSelectbox label,
.stApp .stNumberInput label {
    color: #302344 !important;
}


/* FORM */
[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E3D9EF;
    border-radius: 18px;
    padding: 23px;
}

/* METRICS */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E4D9F0;
    padding: 18px;
    border-radius: 15px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #352344 !important;
}

/* RESULT */
.result-high {
    background: #FFF0F1;
    border: 1px solid #EABEC8;
    border-radius: 18px;
    padding: 25px;
}

.result-high h2, .result-high p {
    color: #8E3048 !important;
}

.result-low {
    background: #F0EAF9;
    border: 1px solid #D7C5ED;
    border-radius: 18px;
    padding: 25px;
}

.result-low h2, .result-low p {
    color: #503879 !important;
}

/* TABLE */
[data-testid="stDataFrame"] {
    background: white;
    border-radius: 12px;
}

hr {
    border-color: #DDD1EC;
}

.footer {
    text-align: center;
    color: #62536F !important;
    padding: 25px 0;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- MODEL LOADING ----------------

MODEL_PATH = "models/best_model.joblib"
RESULTS_PATH = "models/evaluation_results.csv"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

if not os.path.exists(MODEL_PATH):
    st.error("Best model not found. Please run best_model.py first.")
    st.stop()

model = load_model()


# ---------------- SIDEBAR NAVIGATION ----------------

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

with st.sidebar:

    st.markdown(
        '<div class="brand">💜 CardioCheck</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-sub">HEART HEALTH INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### NAVIGATION")

    if st.button("🏠  Dashboard", use_container_width=True):
        st.session_state.page = "Dashboard"

    if st.button("🩺  Risk Assessment", use_container_width=True):
        st.session_state.page = "Risk Assessment"

    if st.button("📊  Model Analytics", use_container_width=True):
        st.session_state.page = "Model Analytics"

    st.divider()

    st.markdown("### About CardioCheck")
    st.write(
        "An AI-powered heart disease risk screening assistant "
        "built using machine learning."
    )

    st.divider()
    st.caption("Version 1.0 | AI Project")


page = st.session_state.page


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to CardioCheck 💜</h1>
        <p>Intelligent heart health screening powered by machine learning.
        Explore patient assessment and model analytics.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Your Screening Workspace</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
            <div class="info-label">AI TECHNOLOGY</div>
            <div class="info-value">Machine Learning</div>
            <div class="info-caption">Classification models</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <div class="info-label">INPUT FEATURES</div>
            <div class="info-value">13 Features</div>
            <div class="info-caption">Patient medical attributes</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <div class="info-label">SELECTED MODEL</div>
            <div class="info-value">Random Forest</div>
            <div class="info-caption">Selected using evaluation results</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">What would you like to do?</div>',
        unsafe_allow_html=True
    )

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="info-card">
            <h3>🩺 Risk Assessment</h3>
            <p>Enter patient information and receive an AI-generated
            heart disease risk screening result.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Risk Assessment →", key="risk_btn",
                     use_container_width=True):
            st.session_state.page = "Risk Assessment"
            st.rerun()

    with b:
        st.markdown("""
        <div class="info-card">
            <h3>📊 Model Analytics</h3>
            <p>Explore accuracy, precision, recall, F1-score and
            model comparison results.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("View Model Analytics →", key="analytics_btn",
                     use_container_width=True):
            st.session_state.page = "Model Analytics"
            st.rerun()

    st.info(
        "Educational screening project only. Results are not medical diagnoses."
    )


# ---------------- RISK ASSESSMENT ----------------

elif page == "Risk Assessment":

    st.markdown("""
    <div class="hero">
        <h1>Patient Risk Assessment</h1>
        <p>Enter patient medical attributes to generate a model screening result.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Patient Information</div>',
        unsafe_allow_html=True
    )

    with st.form("patient_form"):

        col1, col2, col3 = st.columns(3)

        with col1:
            age = st.number_input("Age (years)", 1, 120, 45)
            sex = st.selectbox("Sex", [0, 1],
                format_func=lambda x: "Female" if x == 0 else "Male")
            cp = st.selectbox("Chest Pain Type", [1, 2, 3, 4],
                format_func=lambda x: {
                    1: "Typical Angina",
                    2: "Atypical Angina",
                    3: "Non-Anginal Pain",
                    4: "Asymptomatic"
                }[x])
            trestbps = st.number_input("Resting Blood Pressure", 50, 250, 120)
            chol = st.number_input("Cholesterol (mg/dl)", 50, 600, 200)

        with col2:
            fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1],
                format_func=lambda x: "No" if x == 0 else "Yes")
            restecg = st.selectbox("Resting ECG Results", [0, 1, 2])
            thalach = st.number_input("Maximum Heart Rate", 50, 250, 150)
            exang = st.selectbox("Exercise-Induced Angina", [0, 1],
                format_func=lambda x: "No" if x == 0 else "Yes")
            oldpeak = st.number_input("ST Depression (oldpeak)", 0.0, 10.0, 1.0, step=0.1)

        with col3:
            slope = st.selectbox("Slope of ST Segment", [1, 2, 3])
            ca = st.selectbox("Major Vessels (ca)", [0, 1, 2, 3, 4])
            thal = st.selectbox("Thalassemia (thal)", [3, 6, 7],
                format_func=lambda x: {
                    3: "Normal",
                    6: "Fixed Defect",
                    7: "Reversible Defect"
                }[x])

        submitted = st.form_submit_button(
            "💜 Generate Risk Assessment",
            use_container_width=True
        )

    if submitted:

        input_data = pd.DataFrame([{
            "age": age,
            "sex": sex,
            "cp": cp,
            "trestbps": trestbps,
            "chol": chol,
            "fbs": fbs,
            "restecg": restecg,
            "thalach": thalach,
            "exang": exang,
            "oldpeak": oldpeak,
            "slope": slope,
            "ca": ca,
            "thal": thal
        }])

        prediction = model.predict(input_data)[0]

        st.markdown(
            '<div class="section-title">Screening Result</div>',
            unsafe_allow_html=True
        )

        if prediction == 1:
            st.markdown("""
            <div class="result-high">
                <h2>⚠️ High Risk Pattern Detected</h2>
                <p>The model identified a pattern associated with
                possible heart disease. Professional medical assessment
                may be appropriate.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="result-low">
                <h2>💜 Low Risk Pattern</h2>
                <p>The model did not identify a heart disease pattern
                in the provided information. This does not rule out disease.</p>
            </div>
            """, unsafe_allow_html=True)

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_data)[0]
            classes = list(model.classes_)

            if 1 in classes:
                risk_probability = probabilities[classes.index(1)] * 100
            else:
                risk_probability = 0

            st.markdown("### Model Probability")
            st.metric(
                "Estimated probability for positive class",
                f"{risk_probability:.2f}%"
            )
            st.progress(float(risk_probability / 100))

        st.caption(
            "Educational estimate only. This is not a medical diagnosis."
        )


# ---------------- MODEL ANALYTICS ----------------

elif page == "Model Analytics":

    st.markdown("""
    <div class="hero">
        <h1>Model Analytics & Performance</h1>
        <p>Explore the performance of your trained machine learning models.</p>
    </div>
    """, unsafe_allow_html=True)

    if os.path.exists(RESULTS_PATH):

        results = pd.read_csv(RESULTS_PATH)

        metric_columns = [
            "Accuracy", "Precision", "Recall", "F1-Score"
        ]

        if all(col in results.columns for col in metric_columns):

            best = results.loc[results["F1-Score"].idxmax()]

            m1, m2, m3, m4 = st.columns(4)

            with m1:
                st.metric("Best Model", str(best["Model"]))

            with m2:
                st.metric("Accuracy", f'{best["Accuracy"]:.2f}%')

            with m3:
                st.metric("Recall", f'{best["Recall"]:.2f}%')

            with m4:
                st.metric("F1-Score", f'{best["F1-Score"]:.2f}%')

            st.markdown("### Model Comparison")

            st.dataframe(
                results,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### Performance Visualization")

            st.bar_chart(
                results.set_index("Model")[metric_columns]
            )

            st.markdown("### Why Recall Matters")

            st.write(
                "Recall is important in heart disease screening because "
                "it measures how many actual positive cases are identified "
                "by the model. Higher recall can help reduce false negatives."
            )

        else:
            st.warning("Performance columns are missing in the results file.")

    else:
        st.warning("Please run evaluate.py to generate evaluation results.")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
CARDIOCHECK 💜 | AI-BASED HEART DISEASE RISK SCREENING ASSISTANT
<br>For educational purposes only
</div>
""", unsafe_allow_html=True)
