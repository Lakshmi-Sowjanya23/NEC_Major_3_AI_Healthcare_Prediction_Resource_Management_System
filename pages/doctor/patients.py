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
    
    /* Triage Stream Alert Card Styling */
    .triage-alert {
        background: rgba(244, 63, 94, 0.04);
        border: 1px solid rgba(244, 63, 94, 0.2);
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 12px;
        border-left: 4px solid #F43F5E;
    }
    .triage-meta {
        display: flex;
        justify-content: space-between;
        margin-bottom: 6px;
    }
    .triage-name {
        font-weight: 600;
        color: #FDA4AF;
        font-size: 1rem;
    }
    .triage-marker {
        font-size: 0.78rem;
        background: rgba(244, 63, 94, 0.2);
        color: #F43F5E;
        padding: 2px 8px;
        border-radius: 4px;
        font-weight: 700;
        text-transform: uppercase;
    }
    .triage-body {
        font-size: 0.88rem;
        color: #E2E8F0;
    }
    
    /* Activity Stream Styling */
    .activity-node {
        border-left: 2px solid #1E293B;
        padding-left: 16px;
        position: relative;
        padding-bottom: 16px;
    }
    .activity-node::before {
        content: '';
        position: absolute;
        left: -5px;
        top: 4px;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #06B6D4;
    }
    .activity-time {
        font-size: 0.78rem;
        color: #64748B;
        margin-bottom: 2px;
    }
    .activity-desc {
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
def load_patient_directory_data():
    """Generates synthetic registries for active care tracking metrics."""
    patient_master = {
        "Patient ID": ["PT-8842", "PT-8843", "PT-8844", "PT-8845", "PT-8846", "PT-8847"],
        "Patient Name": ["Alexander Mercer", "Elena Rostova", "Marcus Vance", "Sarah Jenkins", "Dmitri Volkov", "Chloe Frazier"],
        "Age": [34, 29, 52, 41, 67, 31],
        "Gender": ["Male", "Female", "Male", "Female", "Male", "Female"],
        "Disease": ["Essential Hypertension", "Type II Diabetes", "Cardiovascular Vector", "Stable Baseline", "Chronic Kidney Disease", "Acute Rhinitis"],
        "Status": ["Stable", "Observation", "Critical", "Recovered", "Critical", "Recovered"]
    }
    return pd.DataFrame(patient_master)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage master directory dataframe
        df_master = load_patient_directory_data()
        
        # Isolate condition sub-arrays dynamically for section populations
        df_critical = df_master[df_master["Status"] == "Critical"]
        
        total_count = len(df_master)
        critical_count = len(df_critical)
        recovered_count = len(df_master[df_master["Status"] == "Recovered"])
        observation_count = len(df_master[df_master["Status"] == "Observation"])

        # 1. Page Title Header
        st.title("👥 Patient Registry Hub")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Execute baseline census lookup, isolate emergency triage flags, and monitor clinical status trajectories</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Patient Summary Section (KPI Metrics Row)
        st.markdown("<h3 class='section-spacing'>📊 Managed Census Matrix</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Total Active Patients</div>
                    <div class="kpi-value">{total_count} Enrolled</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F43F5E;">
                    <div class="kpi-title">Critical Triage Flags</div>
                    <div class="kpi-value">{critical_count} Alerting</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Recovered (Current Cycle)</div>
                    <div class="kpi-value">{recovered_count} Cleared</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Observation Channels</div>
                    <div class="kpi-value">{observation_count} Tracked</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Patient List Section
        st.markdown("<h3 class='section-spacing'>📋 Master Enrollment Directory</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_master.empty:
                st.dataframe(
                    df_master,
                    use_container_width=True,
                    column_config={
                        "Patient ID": st.column_config.TextColumn("ID Reference"),
                        "Patient Name": st.column_config.TextColumn("Patient Demographics Name"),
                        "Age": st.column_config.NumberColumn("Age (Yrs)", format="%d"),
                        "Gender": st.column_config.TextColumn("Biological Sex"),
                        "Disease": st.column_config.TextColumn("Primary Clinical Diagnosis"),
                        "Status": st.column_config.TextColumn("Triage Tracking Status")
                    },
                    hide_index=True
                )
            else:
                st.info("No records available in global roster matrix arrays.")

        # 4. Split Layout Split for Critical Streams and Activity Feeds
        split_col_left, split_col_right = st.columns(2, gap="large")

        with split_col_left:
            # Critical Patients Section
            st.markdown("<h3 class='section-spacing'>🚨 High-Priority Critical Triage Stream</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                if not df_critical.empty:
                    for _, patient in df_critical.iterrows():
                        st.markdown(f"""
                            <div class="triage-alert">
                                <div class="triage-meta">
                                    <span class="triage-name">{patient['Patient Name']} ({patient['Patient ID']})</span>
                                    <span class="triage-marker">ICU Risk Flag</span>
                                </div>
                                <div class="triage-body">
                                    Diagnosed with <b>{patient['Disease']}</b>. Core biometric vectors cross target limits. Continuously tracking predictive metrics loop.
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                else:
                    st.success("✅ Zero absolute critical triage vectors active across active wards.")
                st.markdown("</div>", unsafe_allow_html=True)

        with split_col_right:
            # Recent Patient Activity Section
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Admission & Treatment Logs</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 8px;'>", unsafe_allow_html=True)
                
                activities = [
                    {"time": "15 Mins Ago", "desc": "Patient Alexander Mercer (PT-8842) submitted updated baseline tracking metrics."},
                    {"time": "1 Hour Ago", "desc": "Prophylaxis immunization data added for Chloe Frazier (PT-8847)."},
                    {"time": "3 Hours Ago", "desc": "Triage alert status updated for Dmitri Volkov (PT-8846) to High Priority Risk."},
                    {"time": "Yesterday", "desc": "Sarah Jenkins (PT-8845) processed through discharge verification pathways."}
                ]
                
                for act in activities:
                    st.markdown(f"""
                        <div class="activity-node">
                            <div class="activity-time">{act['time']}</div>
                            <div class="activity-desc">{act['desc']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as general_patients_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Clinical Directories: {str(general_patients_exception)}")

if __name__ == "__main__":
    main()