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
    
    /* Standardized Card Containers */
    .dashboard-card {
        background: linear-gradient(145deg, #131B2E 0%, #0F1524 100%);
        border: 1px solid #1E293B;
        border-radius: 14px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.4);
    }
    
    /* KPI Summary Cards */
    .kpi-container {
        background: linear-gradient(135deg, #111827 0%, #0B132B 100%);
        border: 1px solid #1E293B;
        border-left: 5px solid #06B6D4; /* Cyan Accent Line */
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
    }
    .kpi-title {
        color: #94A3B8;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        font-weight: 600;
        margin-bottom: 6px;
    }
    .kpi-value {
        color: #FFFFFF;
        font-size: 1.85rem;
        font-weight: 700;
        line-height: 1.2;
    }
    
    /* Critical Care Custom Banners */
    .critical-banner {
        background: rgba(244, 63, 94, 0.04);
        border: 1px solid rgba(244, 63, 94, 0.2);
        border-left: 4px solid #F43F5E;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 12px;
    }
    .critical-header {
        display: flex;
        justify-content: space-between;
        font-weight: 600;
        color: #FDA4AF;
        font-size: 0.95rem;
        margin-bottom: 4px;
    }
    .critical-text {
        font-size: 0.88rem;
        color: #E2E8F0;
    }
    
    /* New Registrations Feed Styling */
    .reg-node {
        border-left: 2px solid #1E293B;
        padding-left: 16px;
        position: relative;
        padding-bottom: 14px;
    }
    .reg-node::before {
        content: '';
        position: absolute;
        left: -5px;
        top: 5px;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #38BDF8;
    }
    .reg-time {
        font-size: 0.78rem;
        color: #64748B;
        margin-bottom: 2px;
    }
    .reg-detail {
        font-size: 0.88rem;
        color: #E2E8F0;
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
# MOCK DATA GENERATION ENGINE
# ==========================================
def load_patient_management_data():
    """Generates synthetic master records for clinical administrative oversight."""
    master_records = {
        "Patient ID": ["PT-9941", "PT-9942", "PT-9943", "PT-9944", "PT-9945", "PT-9946"],
        "Patient Name": ["Eleanor Vance", "Raymond Sterling", "Amara Okafor", "Devon Miller", "Siddharth Nair", "Sophia Lindqvist"],
        "Age": [62, 45, 28, 73, 51, 35],
        "Gender": ["Female", "Male", "Female", "Male", "Male", "Female"],
        "Disease": ["Cardiovascular Failure", "Type II Diabetes", "Stable Recovery Loop", "Acute Respiratory Distress", "Chronic Kidney Disease", "General Observation"],
        "Status": ["Critical", "Active", "Discharged", "Critical", "Active", "Active"]
    }
    return pd.DataFrame(master_records)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load localized administrative matrix arrays
        df_master = load_patient_management_data()
        
        # Sub-isolate filtered arrays dynamically
        df_critical_filter = df_master[df_master["Status"] == "Critical"]
        
        # Formulate core calculation indices
        total_census = len(df_master) + 1278 # Baseline offset representation
        active_census = len(df_master[df_master["Status"] == "Active"]) + 842
        critical_census = len(df_critical_filter)
        new_registrations = 14 # Static daily cycle representation

        # 1. Page Title Header
        st.title("👥 Administrative Patient Management")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Manage global census registries, oversee clinical admission status metrics, and coordinate critical triage priority allocations</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Metrics Row
        st.markdown("<h3 class='section-spacing'>📊 Enterprise Census Metrics</h3>", unsafe_allow_html=True)
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Total Registered Census</div>
                    <div class="kpi-value">{total_census:,} Global</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Active Admissions</div>
                    <div class="kpi-value">{active_census} Admitted</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F43F5E;">
                    <div class="kpi-title">Critical High-Risk Triage</div>
                    <div class="kpi-value">{critical_census} Isolated</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">New Daily Registrations</div>
                    <div class="kpi-value">+{new_registrations} Today</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Patient Records Master Directory Table
        st.markdown("<h3 class='section-spacing'>📋 Master Operational Admission Directory</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_master.empty:
                st.dataframe(
                    df_master,
                    use_container_width=True,
                    column_config={
                        "Patient ID": st.column_config.TextColumn("ID Reference"),
                        "Patient Name": st.column_config.TextColumn("Patient Profile Name"),
                        "Age": st.column_config.NumberColumn("Age", format="%d Yrs"),
                        "Gender": st.column_config.TextColumn("Biological Sex"),
                        "Disease": st.column_config.TextColumn("Primary Clinical Diagnosis"),
                        "Status": st.column_config.TextColumn("Tracking Allocation State")
                    },
                    hide_index=True
                )
            else:
                st.info("Zero records matched inside current administrative index nodes.")

        # 4. Critical Care Triage vs Recent Registrations Grid Split
        layout_left, layout_right = st.columns(2, gap="large")

        with layout_left:
            st.markdown("<h3 class='section-spacing'>🚨 Critical Ward Priority Monitoring</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                if not df_critical_filter.empty:
                    for _, patient in df_critical_filter.iterrows():
                        st.markdown(f"""
                            <div class="critical-banner">
                                <div class="critical-header">
                                    <span>{patient['Patient Name']} ({patient['Patient ID']})</span>
                                    <span>Ward Floor 4 (ICU)</span>
                                </div>
                                <div class="critical-text">
                                    Diagnosed with <b>{patient['Disease']}</b>. Core vitals monitor arrays actively flagged by automated predictive oversight systems.
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                else:
                    st.success("✅ Zero active critical triage indicators mapped on systemic monitoring buffers.")
                    
                st.markdown("</div>", unsafe_allow_html=True)

        with layout_right:
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Portal Registrations</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 10px;'>", unsafe_allow_html=True)
                
                recent_signups = [
                    {"time": "12 Minutes Ago", "detail": "Sophia Lindqvist (PT-9946) successfully validated through intake verification routing networks."},
                    {"time": "45 Minutes Ago", "detail": "Siddharth Nair (PT-9945) processed and assigned onto general ward observation channels."},
                    {"time": "2 Hours Ago", "detail": "Devon Miller (PT-9944) structural registration completed. Immediate ICU emergency triage transfer authorized."},
                    {"time": "4 Hours Ago", "detail": "Amara Okafor (PT-9943) post-op diagnostic check evaluation finalized and filed into records."}
                ]
                
                for registration in recent_signups:
                    st.markdown(f"""
                        <div class="reg-node">
                            <div class="reg-time">{registration['time']}</div>
                            <div class="reg-detail">{registration['detail']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as patient_management_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Admin Patient Directory: {str(patient_management_error)}")

if __name__ == "__main__":
    main()