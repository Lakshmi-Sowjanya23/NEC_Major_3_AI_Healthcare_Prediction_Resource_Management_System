import streamlit as st
import pandas as pd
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
        margin-top: 30px;
        margin-bottom: 15px;
    }
    
    /* Table wrapper styling overrides */
    div[data-testid="stDataFrame"] {
        background-color: #0F1524;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# RECO ENGINE MODEL INTEGRATION BRIDGE
# ==========================================
def parse_treatment_recommendations(disease_name):
    """
    Interfaces with the localized recommendation engine module.
    Falls back gracefully to standard clinical domain mapping if dependencies
    are not found on the active host filesystem path.
    """
    try:
        if os.path.exists("recommendation/treatment_engine.py"):
            from recommendation.treatment_engine import get_treatment_recommendation
            return get_treatment_recommendation(disease_name)
        else:
            raise ImportError("Recommendation engine module unavailable.")
            
    except (ImportError, ModuleNotFoundError):
        # Fallback Engine Execution Block: Domain mapping rules for standalone stability
        sanitized_input = disease_name.strip().lower()
        
        if "hyper" in sanitized_input or "blood pressure" in sanitized_input:
            return {
                "specialist": "Dr. Helen Aris (Consultant Cardiologist)",
                "tests": ["Ambulatory BP Monitoring (24h)", "Basic Metabolic Panel (BMP)", "Electrocardiogram (ECG)"],
                "advice": [
                    "Initiate baseline pharmacological loop controls (e.g., ACE inhibitors).",
                    "Restrict dietary sodium intake to less than 1,500 mg per day.",
                    "Schedule formal continuous echocardiogram evaluation maps within 14 operational cycles."
                ]
            }
        elif "diabet" in sanitized_input or "sugar" in sanitized_input:
            return {
                "specialist": "Dr. Jonathan Reed (Senior Endocrinologist)",
                "tests": ["Fasting Plasma Glucose Test", "Hemoglobin A1C (HbA1c)", "Fast Insulin Assays"],
                "advice": [
                    "Formulate target low glycemic-index nutritional profiling schemas.",
                    "Establish a mandatory thrice-daily postprandial blood glucose registry loop.",
                    "Screen peripheral vascular pathways to map downstream neuropathy risks."
                ]
            }
        else:
            # Default fallback clinical matrix mapping for unclassified or obscure inputs
            return {
                "specialist": "Dr. Sarah Jenkins (Primary Care & General Medicine Consultant)",
                "tests": ["Complete Blood Count (CBC) with Differential", "Comprehensive Metabolic Panel (CMP)"],
                "advice": [
                    "Schedule an in-person multi-system tracking run to isolate secondary pathoneurotic data.",
                    "Maintain standard structural vitals monitoring protocols.",
                    "Re-evaluate diagnostic trajectory if current baseline parameters deviate."
                ],
                "default_triggered": True
            }


# ==========================================
# MOCK DATA GENERATION ENGINE
# ==========================================
def load_recent_recommendations():
    """Generates synthetic historical logging indices for doctor review tracking."""
    recent_logs = {
        "Log ID": ["REC-9022", "REC-9021", "REC-9020", "REC-9019"],
        "Query Condition": ["Essential Hypertension", "Type II Diabetes", "Cardiovascular Vector", "Chronic Migraine Syndrome"],
        "Assigned Specialist": ["Dr. Helen Aris", "Dr. Jonathan Reed", "Dr. Helen Aris", "Dr. Sarah Jenkins"],
        "Status": ["Dispatched to EHR", "Dispatched to EHR", "Pending Review", "Dispatched to EHR"]
    }
    return pd.DataFrame(recent_logs)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage arrays
        df_recent = load_recent_recommendations()

        # 1. Page Title Header
        st.title("🧪 Treatment Recommendation Framework")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Query medical knowledge bases to synthesize automated clinical plans, diagnostics routing, and specialist assignments</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Layout Structure Configuration: Input Box vs Active Dashboard Outputs
        main_col, side_col = st.columns([3, 2], gap="large")

        with main_col:
            st.markdown("<h3 class='section-spacing'>🔍 Query Clinical Pathways</h3>", unsafe_allow_html=True)
            
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                # Input Selection Field
                disease_name = st.text_input(
                    "Indicate Target Pathology / Illness Terminology",
                    value="Essential Hypertension",
                    placeholder="Enter condition keyword (e.g., Diabetes, Hypertension...)",
                    help="Matches alphanumeric input strings against system knowledge layers to fetch core care pathways."
                )
                
                st.markdown("<div style='margin-top: 15px;'></div>", unsafe_allow_html=True)
                
                # Submission Activation Button Trigger
                generate_triggered = st.button("🧪 Compile Treatment Framework", use_container_width=True)
                
                st.markdown("</div>", unsafe_allow_html=True)

            # Output Section Processing Block
            if generate_triggered and disease_name.strip():
                # Query local logic matrix engines
                recommendations = parse_treatment_recommendations(disease_name)
                
                if recommendations.get("default_triggered", False):
                    st.info("ℹ️ System Alert: Condition unmapped on localized registers. Rendering general health baseline parameters.")
                
                st.markdown("<h3 class='section-spacing'>📋 System Generated Clinical Pathway Blueprint</h3>", unsafe_allow_html=True)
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
                    
                    # 3. Clinical Advice Block
                    st.markdown("""
                        <div class="rec-card" style="border-left-color: #10B981;">
                            <div class="rec-label">📋 General Clinical Advice & Protocols</div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("<ul class='rec-list'>", unsafe_allow_html=True)
                    for tip in recommendations["advice"]:
                        st.markdown(f"<li>{tip}</li>", unsafe_allow_html=True)
                    st.markdown("</ul></div>", unsafe_allow_html=True)
                    
            elif generate_triggered:
                st.warning("⚠️ Input criteria validation missing. Key in valid terminology before executing framework compiles.")

        with side_col:
            # 3. Recent Recommendations Section
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Clinical Compilations Log</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding: 15px;'>", unsafe_allow_html=True)
                
                if not df_recent.empty:
                    st.dataframe(
                        df_recent,
                        use_container_width=True,
                        column_config={
                            "Log ID": st.column_config.TextColumn("Ref ID"),
                            "Query Condition": st.column_config.TextColumn("Queried Case"),
                            "Assigned Specialist": st.column_config.TextColumn("Mapped Expert"),
                            "Status": st.column_config.TextColumn("Workflow Phase")
                        },
                        hide_index=True
                    )
                else:
                    st.info("No query logs compiled inside active runtime buffers.")
                    
                st.markdown("</div>", unsafe_allow_html=True)
                
            # Quick Insight Sub-Panel
            st.markdown("""
                <div class="dashboard-card" style="background: rgba(6, 182, 212, 0.02); border-color: rgba(6, 182, 212, 0.15);">
                    <h4 style="color: #06B6D4 !important; margin-top: 0; font-size: 0.95rem;">💡 Engine Clinical Context</h4>
                    <p style="color: #94A3B8; font-size: 0.85rem; line-height: 1.5; margin-bottom: 0;">
                        Recommendation matrices map parameters dynamically to help clinicians accelerate downstream triage pipelines. Direct practitioner review is required before archiving paths to active patient Electronic Health Records (EHR).
                    </p>
                </div>
            """, unsafe_allow_html=True)

    except Exception as recommendation_engine_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Treatment Pathways Matrix: {str(recommendation_engine_exception)}")

if __name__ == "__main__":
    main()