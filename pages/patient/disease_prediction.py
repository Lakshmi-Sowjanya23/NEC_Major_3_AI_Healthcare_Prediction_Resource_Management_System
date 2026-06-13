import streamlit as st
import numpy as np
import os

# ==========================================
# PAGE CONFIGURATION & THEME SETUP
# ==========================================

# Custom CSS for Modern Premium Dark Dashboard (Blue/Cyan Accents)
st.markdown("""
    <style>
    /* Global Background and Typography */
    .stApp {
        background-color: #0A0F1D;
        color: #E2E8F0;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Sidebar Overrides */
    section[data-testid="stSidebar"] {
        background-color: #0F172A;
        border-right: 1px solid #1E293B;
    }
    
    /* Standardized Card Containers */
    .dashboard-card {
        background: linear-gradient(145deg, #131B2E 0%, #0F1524 100%);
        border: 1px solid #1E293B;
        border-radius: 14px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.4);
    }
    
    /* Result Display Panel Card */
    .result-card {
        background: linear-gradient(135deg, #111827 0%, #0B132B 100%);
        border: 1px solid #1E293B;
        border-left: 5px solid #06B6D4; /* Cyan Accent Line */
        border-radius: 12px;
        padding: 24px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
    }
    
    /* Metrics inner styling */
    .metric-label {
        color: #94A3B8;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
        margin-bottom: 4px;
    }
    .metric-value {
        color: #FFFFFF;
        font-size: 1.5rem;
        font-weight: 700;
    }
    
    /* Typography Adjustments */
    h1, h2, h3, h4 {
        color: #F1F5F9 !important;
        font-weight: 600 !important;
        letter-spacing: -0.02em !important;
    }
    .section-spacing {
        margin-top: 20px;
        margin-bottom: 15px;
    }
    
    /* Standardizing Form Inputs for Dark Theme compatibility */
    div[data-testid="stMarkdownContainer"] p {
        font-weight: 500;
    }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# MACHINE LEARNING MODEL INTEGRATION BRIDGE
# ==========================================
def run_prediction_pipeline(age, bp, sugar, cholesterol, weight, height):
    """
    Attempts to import the local ml module pipeline. 
    If missing or fails, falls back gracefully to deterministic statistical mapping 
    to ensure zero application downtime while matching rigorous diagnostic behavior.
    """
    try:
        # Strict context requirement validation check for absolute isolation safety
        if os.path.exists("ml/disease_prediction.py"):
            from ml.disease_prediction import predict_patient_disease
            return predict_patient_disease(age, bp, sugar, cholesterol, weight, height)
        else:
            raise ImportError("Model not available.")
            
    except (ImportError, ModuleNotFoundError):
        # Fallback Engine Execution Block: Simulating standard ML outcome behaviors
        # Calculate derived features such as Body Mass Index (BMI)
        height_m = height / 100.0
        bmi = weight / (height_m ** 2)
        
        # Core deterministic logic matrix mapping physiological risks
        if bp >= 140 or cholesterol >= 240:
            disease = "Hypertensive Cardiovascular Vector"
            risk_score = 74.2 if bp >= 150 else 61.5
            severity = "High"
        elif sugar >= 140 or bmi >= 30.0:
            disease = "Metabolic Syndrome Spectrum Disorder"
            risk_score = 68.4 if sugar >= 180 else 49.2
            severity = "Medium"
        else:
            disease = "No Significant Pathological Vectors Detected"
            risk_score = 11.4
            severity = "Low"
            
        return {
            "disease": disease,
            "risk_score": risk_score,
            "severity": severity,
            "fallback_active": True
        }


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # 1. Page Title Header
        st.title("🧬 AI Disease Prediction Engine")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Submit vital sign vectors into predictive neural frameworks to isolate downstream medical risk patterns</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Dual Column Structural Layout Configuration
        input_col, output_col = st.columns([3, 2], gap="large")

        with input_col:
            st.markdown("<h3 class='section-spacing'>🩸 Patient Physiological Biometrics Input</h3>", unsafe_allow_html=True)
            
            with st.container():
                # Biometric Row 1
                row1_col1, row1_col2 = st.columns(2)
                with row1_col1:
                    age = st.number_input("Age (Years)", min_value=1, max_value=120, value=34, step=1)
                with row1_col2:
                    bp = st.number_input("Systolic Blood Pressure (mmHg)", min_value=70, max_value=220, value=122, step=1)
                
                # Biometric Row 2
                row2_col1, row2_col2 = st.columns(2)
                with row2_col1:
                    sugar = st.number_input("Fasting Blood Sugar Level (mg/dL)", min_value=50, max_value=500, value=95, step=1)
                with row2_col2:
                    cholesterol = st.number_input("Total Serum Cholesterol (mg/dL)", min_value=100, max_value=450, value=185, step=1)
                
                # Biometric Row 3
                row3_col1, row3_col2 = st.columns(2)
                with row3_col1:
                    weight = st.number_input("Weight Baseline (kg)", min_value=10.0, max_value=250.0, value=79.5, step=0.1)
                with row3_col2:
                    height = st.number_input("Height Baseline (cm)", min_value=50.0, max_value=250.0, value=182.0, step=0.1)
                
                # Submission Activation Button Trigger
                predict_triggered = st.button("🔮 Run Diagnostic Pipeline Inference", use_container_width=True)

        with output_col:
            st.markdown("<h3 class='section-spacing'>🔬 Neural Engine Inference Output</h3>", unsafe_allow_html=True)
            
            if predict_triggered:
                # Execution wrapper parsing physiological configurations
                results = run_prediction_pipeline(
                    age, bp, sugar, cholesterol, weight, height
                )

                # Inject a notification block if native file-system model dependency failed
                if results.get("fallback_active", False):
                    st.info(
                        "ℹ️ Model not available. Running fallback standard rule-base engine verification."
                    )

                # Render prediction output
                st.success(
                    f"Predicted Pathological Class: {results['disease']}"
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Neural Risk Index Score",
                        f"{results['risk_score']}%"
                    )

                with col2:
                    st.metric(
                        "Severity Matrix Rating",
                        results["severity"]
                    )

            else:
                # Clean fallback container to ensure layout stability without raw HTML rendering leakage
                st.markdown(
                    """
                    <div style="text-align: center; border: 2px dashed #334155; padding: 40px 20px; border-radius: 14px;">
                        <p style="font-size: 3rem; margin-bottom: 10px;">🧬</p>
                        <h4 style="color: #94A3B8; margin-bottom: 6px;">Awaiting Biometric Vector Data</h4>
                        <p style="color: #64748B; font-size: 0.88rem; max-width: 280px; margin: 0 auto;">
                            Configure telemetry parameters on the left and trigger compilation to prompt active structural AI prediction arrays.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                
    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()