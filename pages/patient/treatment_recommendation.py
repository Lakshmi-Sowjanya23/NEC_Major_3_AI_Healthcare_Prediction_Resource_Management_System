import streamlit as st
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
    
    /* Recommendation Output Block Design */
    .rec-card {
        background: linear-gradient(135deg, #111827 0%, #0B132B 100%);
        border: 1px solid #1E293B;
        border-left: 5px solid #06B6D4; /* Cyan Accent Line */
        border-radius: 12px;
        padding: 22px;
        margin-bottom: 16px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
    }
    
    .rec-label {
        color: #94A3B8;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
        margin-bottom: 6px;
    }
    
    .rec-value {
        color: #FFFFFF;
        font-size: 1.15rem;
        font-weight: 600;
    }
    
    /* Custom List Bullets for Dark Theme */
    .rec-list {
        margin: 0;
        padding-left: 20px;
        color: #E2E8F0;
        font-size: 0.95rem;
        line-height: 1.6;
    }
    .rec-list li {
        margin-bottom: 6px;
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
    </style>
""", unsafe_allow_html=True)


# ==========================================
# RECO ENGINE MODEL INTEGRATION BRIDGE
# ==========================================
def parse_treatment_recommendations(disease_name):
    """
    Interfaces with the localized recommendation system module.
    Falls back gracefully to standard clinical domain mapping if dependencies
    are not found on the active host filesystem path.
    """
    try:
        # Standard context verification validation path logic check
        if os.path.exists("recommendation/treatment_engine.py"):
            from recommendation.treatment_engine import get_treatment_recommendation
            return get_treatment_recommendation(disease_name)
        else:
            raise ImportError("Recommendation engine file missing.")
            
    except (ImportError, ModuleNotFoundError):
        # Fallback Engine Execution Block: Domain mapping rules for standalone stability
        sanitized_input = disease_name.strip().lower()
        
        # Knowledge Graph Matching Matrix
        if "hyper" in sanitized_input or "blood pressure" in sanitized_input:
            return {
                "specialist": "Dr. Helen Aris (Consultant Cardiologist)",
                "tests": ["Ambulatory BP Monitoring (24h)", "Basic Metabolic Panel (BMP)", "Electrocardiogram (ECG)"],
                "advice": [
                    "Maintain continuous dietary sodium restrictions (<1,500 mg per day).",
                    "Engage in 30 minutes of moderate-intensity aerobic physical exercise 5 days a week.",
                    "Log vital signs inside the baseline tracking component twice daily."
                ]
            }
        elif "diabet" in sanitized_input or "sugar" in sanitized_input:
            return {
                "specialist": "Dr. Jonathan Reed (Senior Endocrinologist)",
                "tests": ["Fasting Plasma Glucose Test", "Hemoglobin A1C (HbA1c)", "Fast Insulin Assays"],
                "advice": [
                    "Prioritize low glycemic-index complex carbohydrates and optimize total caloric pacing.",
                    "Closely monitor postprandial glucose margins to isolate spikes.",
                    "Ensure adequate hydration levels to safeguard systemic metabolic balance."
                ]
            }
        else:
            # Default fallback clinical matrix mapping for unclassified or obscure inputs
            return {
                "specialist": "Dr. Sarah Jenkins (Primary Care & General Medicine Consultant)",
                "tests": ["Complete Blood Count (CBC) with Differential", "Comprehensive Metabolic Panel (CMP)"],
                "advice": [
                    "Schedule an in-person diagnostic evaluation tracking to isolate secondary indicators.",
                    "Ensure consistent resting patterns (7-8 hours nightly physiological recovery).",
                    "Keep track of emerging changes across core telemetry lines."
                ],
                "default_triggered": True
            }


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # 1. Page Title Header
        st.title("🧪 AI Treatment Recommendation Panel")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Query customized therapeutic pathways, recommended specialist mapping, and target lab orders built on clinical knowledge bases</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Dual Column Structural Layout Configuration
        input_col, output_col = st.columns([2, 3], gap="large")

        with input_col:
            st.markdown("<h3 class='section-spacing'>🔍 Specify Target Diagnosis</h3>", unsafe_allow_html=True)
            
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                # Input Field
                disease_name = st.text_input(
                    "Indicate Disease / Condition Terminology",
                    value="",
                    placeholder="e.g., Hypertension, Diabetes, or general symptoms...",
                    help="Enter the target condition to match against the rule-base clinical recommendations matrix."
                )
                
                st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
                
                # Action Execution Button Trigger
                generate_triggered = st.button("🧪 Compile Treatment Framework", use_container_width=True)
                
                st.markdown("</div>", unsafe_allow_html=True)

        with output_col:
            st.markdown("<h3 class='section-spacing'>📋 System Generated Clinical Pathways</h3>", unsafe_allow_html=True)
            
            if generate_triggered and disease_name.strip():
                # Execute pipeline query block
                recommendations = parse_treatment_recommendations(disease_name)
                
                # Check if default path was selected due to unmapped search keys
                if recommendations.get("default_triggered", False):
                    st.info("ℹ️ Disease unmapped on localized registers. Rendering general health baseline parameters.")
                
                # Render Compiled Therapeutic Outputs
                with st.container():
                    
                    # 1. Specialist Assignment Block
                    st.markdown(f"""
                        <div class="rec-card" style="border-left-color: #A78BFA;">
                            <div class="rec-label">👤 Recommended Clinical Specialist</div>
                            <div class="rec-value" style="color: #C084FC;">{recommendations["specialist"]}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    # 2. Lab Testing Diagnostics Block
                    st.markdown("""
                        <div class="rec-card" style="border-left-color: #06B6D4;">
                            <div class="rec-label">🔬 Suggested Diagnostic Tests</div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("<ul class='rec-list'>", unsafe_allow_html=True)
                    for test in recommendations["tests"]:
                        st.markdown(f"<li>{test}</li>", unsafe_allow_html=True)
                    st.markdown("</ul></div>", unsafe_allow_html=True)
                    
                    # 3. Preventative Lifestyle Advice Block
                    st.markdown("""
                        <div class="rec-card" style="border-left-color: #10B981;">
                            <div class="rec-label">🥗 General Preventive Care Advice</div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("<ul class='rec-list'>", unsafe_allow_html=True)
                    for tip in recommendations["advice"]:
                        st.markdown(f"<li>{tip}</li>", unsafe_allow_html=True)
                    st.markdown("</ul></div>", unsafe_allow_html=True)
                    
            elif generate_triggered:
                st.warning("⚠️ Input criteria validation missing. Please key in a legitimate condition string before submitting queries.")
            else:
                # Default empty baseline template state representation when user interaction is pending
                st.markdown("""
                    <div class="dashboard-card" style="text-align: center; border-style: dashed; border-color: #334155; padding: 75px 20px;">
                        <p style="color: #64748B; font-size: 3rem; margin-bottom: 10px;">📋</p>
                        <h4 style="color: #94A3B8 !important; margin-bottom: 6px;">Therapeutic Blueprint Dormant</h4>
                        <p style="color: #64748B; font-size: 0.88rem; max-width: 320px; margin: 0 auto;">
                            Provide valid pathological terminology in the interface block options to run clinical data correlations.
                        </p>
                    </div>
                """, unsafe_allow_html=True)

    except Exception as operational_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Treatment Pathway Module: {str(operational_error)}")

if __name__ == "__main__":
    main()