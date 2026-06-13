import streamlit as st
import pandas as pd
from datetime import datetime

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
    
    /* Container Cards */
    .profile-card {
        background: linear-gradient(145deg, #131B2E 0%, #0F1524 100%);
        border: 1px solid #1E293B;
        border-radius: 14px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.4);
    }
    
    /* Profile Summary Specific Card */
    .summary-card {
        background: linear-gradient(135deg, #111827 0%, #0B132B 100%);
        border: 1px solid #1E293B;
        border-left: 5px solid #06B6D4; /* Cyan Accent Line */
        border-radius: 12px;
        padding: 22px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
    }
    
    /* Label & Data Value Grid Design */
    .info-label {
        color: #94A3B8;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-weight: 600;
        margin-bottom: 4px;
    }
    .info-value {
        color: #FFFFFF;
        font-size: 1.1rem;
        font-weight: 500;
        margin-bottom: 18px;
    }
    
    /* Medical Tags */
    .medical-tag {
        display: inline-block;
        background-color: #1E293B;
        border: 1px solid #334155;
        color: #38BDF8;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.88rem;
        margin-right: 6px;
        margin-bottom: 6px;
        font-weight: 500;
    }
    .alert-tag {
        display: inline-block;
        background-color: #2D1A22;
        border: 1px solid #4C1D24;
        color: #FB7185;
        padding: 4px 10px;
        border-radius: 6px;
        font-size: 0.88rem;
        margin-right: 6px;
        margin-bottom: 6px;
        font-weight: 500;
    }
    
    /* Typography Overrides */
    h1, h2, h3, h4 {
        color: #F1F5F9 !important;
        font-weight: 600 !important;
        letter-spacing: -0.02em !important;
    }
    .section-spacing {
        margin-top: 25px;
        margin-bottom: 15px;
    }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # 1. Page Title Header
        st.title("👤 Patient Profile")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Manage personal data, core biometrics, and verified clinical histories</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Profile Summary Banner Section
        st.markdown("<h3 class='section-spacing'>📝 Clinical Profile Executive Summary</h3>", unsafe_allow_html=True)
        with st.container():
            st.markdown("""
                <div class="summary-card">
                    <h4 style="margin: 0 0 8px 0; color: #06B6D4 !important;">AI Status: Baseline Stable</h4>
                    <p style="color: #E2E8F0; margin: 0; font-size: 0.95rem; line-height: 1.5;">
                        Patient <b>Alexander Mercer</b> exhibits regular cardiovascular telemetry metrics with an optimal recovery probability score of 94.8%. 
                        All recorded genetic markers, lifestyle risk profiles, and historical phenotypes have been securely compiled into the localized clinical ecosystem. 
                        No immediate therapeutic overrides or urgent diagnostics are pending.
                    </p>
                </div>
            """, unsafe_allow_html=True)

        # 3. Personal Information Section
        st.markdown("<h3 class='section-spacing'>🧬 Personal Demographics & Biometrics</h3>", unsafe_allow_html=True)
        with st.container():
            p_col1, p_col2, p_col3 = st.columns(3)
            
            with p_col1:
                st.markdown('<div class="info-label">👤 Full Name</div>', unsafe_allow_html=True)
                st.markdown('<div class="info-value">Alexander Mercer</div>', unsafe_allow_html=True)
                
                st.markdown('<div class="info-label">⏳ Age / DOB</div>', unsafe_allow_html=True)
                st.markdown('<div class="info-value">34 Years (June 18, 1991)</div>', unsafe_allow_html=True)
                
            with p_col2:
                st.markdown('<div class="info-label">⚥ Gender Identification</div>', unsafe_allow_html=True)
                st.markdown('<div class="info-value">Male (He/Him)</div>', unsafe_allow_html=True)
                
                st.markdown('<div class="info-label">📏 Height Baseline</div>', unsafe_allow_html=True)
                st.markdown('<div class="info-value">182 cm</div>', unsafe_allow_html=True)
                
            with p_col3:
                st.markdown('<div class="info-label">⚖️ Weight Baseline</div>', unsafe_allow_html=True)
                st.markdown('<div class="info-value">79.5 kg</div>', unsafe_allow_html=True)
                
                st.markdown('<div class="info-label">🩸 Blood Group</div>', unsafe_allow_html=True)
                st.markdown('<div class="info-value"><span class="medical-tag" style="color:#F43F5E; border-color:#F43F5E; background:#2D1520; margin:0;">O Positive (O+)</span></div>', unsafe_allow_html=True)
            

        # 4. Medical Information Section
        st.markdown("<h3 class='section-spacing'>📋 Medical History & Policy Verification</h3>", unsafe_allow_html=True)
        with st.container():
            
            m_col1, m_col2 = st.columns(2)
            
            with m_col1:
                st.markdown('<div class="info-label">⚠️ Known Allergies / Hyper-reactions</div>', unsafe_allow_html=True)
                st.markdown("""
                    <div style="margin-bottom: 18px;">
                        <span class="alert-tag">Penicillin</span>
                        <span class="alert-tag">Tree Nuts</span>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown('<div class="info-label">🏥 Documented Medical Conditions</div>', unsafe_allow_html=True)
                st.markdown("""
                    <div style="margin-bottom: 18px;">
                        <span class="medical-tag">Mild Essential Hypertension</span>
                        <span class="medical-tag">Seasonal Allergic Rhinitis</span>
                    </div>
                """, unsafe_allow_html=True)
                
            with m_col2:
                st.markdown('<div class="info-label">🌳 Verified Family Medical History</div>', unsafe_allow_html=True)
                st.markdown("""
                    <div style="margin-bottom: 18px;">
                        <span class="medical-tag">Paternal: Type II Diabetes mellitus</span>
                        <span class="medical-tag">Maternal: Coronary Artery Disease</span>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown('<div class="info-label">🛡️ Insurance Details & Policy Coverage</div>', unsafe_allow_html=True)
                st.markdown("""
                    <div class="info-value" style="font-size: 0.95rem; line-height: 1.4;">
                        <b>Provider:</b> Blue Cross Premium Health Plan<br>
                        <b>Policy ID:</b> BC-99482-AM<br>
                        <b>Coverage Group:</b> Corporate Elite Tier (100% Diagnostic Cover)
                    </div>
                """, unsafe_allow_html=True)
            

    except Exception as profile_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Profile Framework: {str(profile_exception)}")

if __name__ == "__main__":
    main()