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
    
    /* Specialist Profile Badge Design */
    .specialist-badge {
        background: rgba(6, 182, 212, 0.04);
        border: 1px solid rgba(6, 182, 212, 0.2);
        border-left: 4px solid #06B6D4;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 12px;
    }
    .specialist-header {
        display: flex;
        justify-content: space-between;
        font-weight: 600;
        color: #22D3EE;
        font-size: 0.95rem;
        margin-bottom: 4px;
    }
    .specialist-text {
        font-size: 0.88rem;
        color: #E2E8F0;
    }
    
    /* Registration Node Timeline Styling */
    .doc-node {
        border-left: 2px solid #1E293B;
        padding-left: 16px;
        position: relative;
        padding-bottom: 14px;
    }
    .doc-node::before {
        content: '';
        position: absolute;
        left: -5px;
        top: 5px;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #38BDF8;
    }
    .doc-time {
        font-size: 0.78rem;
        color: #64748B;
        margin-bottom: 2px;
    }
    .doc-detail {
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
def load_doctor_management_data():
    """Generates synthetic personnel records for medical administrative staff management."""
    staff_records = {
        "Doctor ID": ["DOC-1021", "DOC-1022", "DOC-1023", "DOC-1024", "DOC-1025", "DOC-1026"],
        "Doctor Name": ["Dr. Helen Aris", "Dr. Jonathan Reed", "Dr. Sarah Jenkins", "Dr. Marcus Vance", "Dr. Alan Turing", "Dr. Clara Barton"],
        "Department": ["Cardiology", "Endocrinology", "General Medicine", "Neurology", "Medical AI Informatics", "Emergency Medicine"],
        "Experience": [14, 9, 11, 16, 5, 8],
        "Qualification": ["MD, DM (Cardio)", "MD, FACP", "MD (Internal Med)", "MD, PhD (Neuro)", "PhD (Bioinformatics)", "MD, Facep"],
        "Status": ["On Duty", "On Duty", "On Call", "On Duty", "Research Leave", "On Duty"]
    }
    return pd.DataFrame(staff_records)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load localized administrative dataset matrix
        df_docs = load_doctor_management_data()
        
        # Calculate dynamic matrix parameters for KPIs
        total_docs = len(df_docs) + 40  # Static baseline representation asset
        active_docs = len(df_docs[df_docs["Status"].isin(["On Duty", "On Call"])]) + 32
        specialists_count = len(df_docs[df_docs["Experience"] >= 10]) + 18
        new_onboarded = 3  # Tracked additions inside current scheduling window

        # 1. Page Title Header
        st.title("🩺 Administrative Doctor Management")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Supervise clinician directories, track active duty shift availability status, and oversee specialty allocations across medical squads</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Metrics Row
        st.markdown("<h3 class='section-spacing'>📊 Medical Staff Metrics Overview</h3>", unsafe_allow_html=True)
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Total Staff Physicians</div>
                    <div class="kpi-value">{total_docs} Attending</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Active Available Status</div>
                    <div class="kpi-value">{active_docs} Engaged</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Senior Consultants / Specialists</div>
                    <div class="kpi-value">{specialists_count} Experts</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">New Credentials Added</div>
                    <div class="kpi-value">+{new_onboarded} This Month</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Doctor Records Master Directory Table
        st.markdown("<h3 class='section-spacing'>📋 Master Medical Staff Registry</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_docs.empty:
                st.dataframe(
                    df_docs,
                    use_container_width=True,
                    column_config={
                        "Doctor ID": st.column_config.TextColumn("ID Reference"),
                        "Doctor Name": st.column_config.TextColumn("Practitioner Identity"),
                        "Department": st.column_config.TextColumn("Clinical Assignment"),
                        "Experience": st.column_config.NumberColumn("Tenure (Years)", format="%d Yrs"),
                        "Qualification": st.column_config.TextColumn("Board Accreditation"),
                        "Status": st.column_config.TextColumn("Current Shift Status")
                    },
                    hide_index=True
                )
            else:
                st.info("Zero practitioner profiles located inside current directories.")

        # 4. Specialist Profiles Matrix vs Onboarding Registration Updates Split Grid
        layout_left, layout_right = st.columns(2, gap="large")

        with layout_left:
            st.markdown("<h3 class='section-spacing'>⭐ High-Experience Specialty Lead Profiles</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                # Filter senior consultants dynamically
                df_seniors = df_docs[df_docs["Experience"] >= 12]
                
                if not df_seniors.empty:
                    for _, doc in df_seniors.iterrows():
                        st.markdown(f"""
                            <div class="specialist-badge">
                                <div class="specialist-header">
                                    <span>{doc['Doctor Name']} ({doc['Doctor ID']})</span>
                                    <span>{doc['Department']} Head</span>
                                </div>
                                <div class="specialist-text">
                                    Accredited with <b>{doc['Qualification']}</b> carrying <b>{doc['Experience']} years</b> of high-tier operations experience. Under active duty assignment.
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                else:
                    st.warning("No senior consultants with specialized parameters indexed inside database.")
                    
                st.markdown("</div>", unsafe_allow_html=True)

        with layout_right:
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Clinical Staff Onboarding</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 10px;'>", unsafe_allow_html=True)
                
                recent_hires = [
                    {"time": "2 Days Ago", "detail": "Dr. Alan Turing (DOC-1025) credential routing verified. Assigned to AI Predictive Health Informatics Research Loop."},
                    {"time": "5 Days Ago", "detail": "Dr. Clara Barton (DOC-1026) verified through local Emergency Medicine department registries. Shift schedules updated."},
                    {"time": "1 Week Ago", "detail": "Dr. Jonathan Reed (DOC-1022) underwent mandatory electronic hospital compliance review loop. Passed validation."},
                    {"time": "2 Weeks Ago", "detail": "Dr. Sarah Jenkins (DOC-1023) credentials activated for systemic electronic cross-consultation pipelines."}
                ]
                
                for staff_node in recent_hires:
                    st.markdown(f"""
                        <div class="doc-node">
                            <div class="doc-time">{staff_node['time']}</div>
                            <div class="doc-detail">{staff_node['detail']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as doctor_management_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Admin Doctor Directory: {str(doctor_management_error)}")

if __name__ == "__main__":
    main()