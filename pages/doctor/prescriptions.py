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
    
    /* Timeline Node Styling */
    .timeline-node {
        border-left: 2px solid #1E293B;
        padding-left: 16px;
        position: relative;
        padding-bottom: 16px;
    }
    .timeline-node::before {
        content: '';
        position: absolute;
        left: -5px;
        top: 4px;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: #06B6D4;
    }
    .timeline-time {
        font-size: 0.78rem;
        color: #64748B;
        margin-bottom: 2px;
    }
    .timeline-text {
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
def load_prescription_management_data():
    """Generates synthetic, structured data frames for doctor-side pharmaceutical workflows."""
    # Active Prescriptions Dataset
    active_data = {
        "Prescription ID": ["RX-77412", "RX-77413", "RX-75210", "RX-78901"],
        "Patient Name": ["Alexander Mercer", "Elena Rostova", "Marcus Vance", "Sarah Jenkins"],
        "Medicine Name": ["Lisinopril 10mg", "Atorvastatin 20mg", "Metformin 500mg", "Fluticasone Propionate"],
        "Dosage": ["1 Tablet daily", "1 Tablet at bedtime", "1 Tablet twice daily", "2 Sprays each nostril"],
        "Duration": ["30 Days (Refillable)", "90 Days (Refillable)", "60 Days", "30 Days"],
        "Status": ["Active", "Active", "Active", "Active"]
    }
    
    # Historical/Completed Prescriptions Dataset
    history_data = {
        "Prescription ID": ["RX-62104", "RX-59821", "RX-55410"],
        "Patient Name": ["Marcus Vance", "Sarah Jenkins", "John Doe"],
        "Medicine Name": ["Amoxicillin 500mg", "Cetirizine 10mg", "Ibuprofen 400mg"],
        "Dosage": ["1 Capsule 3x daily", "1 Tablet daily", "1 Tablet as needed"],
        "Duration": ["10 Days (Course Ended)", "30 Days (Course Ended)", "7 Days (Course Ended)"],
        "Status": ["Completed", "Completed", "Completed"]
    }
    
    return pd.DataFrame(active_data), pd.DataFrame(history_data)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage arrays
        df_active, df_history = load_prescription_management_data()

        # 1. Page Title Header
        st.title("💊 Prescription Formulary Registry")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Authorize therapeutic regimens, track patient pharmacological compliance loops, and handle incoming electronic refill submissions</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Prescription Summary Section (KPI Metrics Row)
        st.markdown("<h3 class='section-spacing'>📊 Clinical Pharmacy Metrics</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Active Regimens Tracked</div>
                    <div class="kpi-value">{len(df_active)} Active Rx</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Completed Courses (Archived)</div>
                    <div class="kpi-value">{len(df_history)} Closed</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Pending Refill Tasks</div>
                    <div class="kpi-value">3 Awaiting</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Medicines Issued Today</div>
                    <div class="kpi-value">5 Dispatched</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Structural Split Into Active Lists & Activity Logs
        main_col, side_col = st.columns([3, 2], gap="large")

        with main_col:
            # Active Prescriptions Section
            st.markdown("<h3 class='section-spacing'>⚡ Active Therapeutic Formularies</h3>", unsafe_allow_html=True)
            with st.container():
                if not df_active.empty:
                    st.dataframe(
                        df_active,
                        use_container_width=True,
                        column_config={
                            "Prescription ID": st.column_config.TextColumn("Rx ID"),
                            "Patient Name": st.column_config.TextColumn("Target Patient"),
                            "Medicine Name": st.column_config.TextColumn("Pharmaceutical Compound"),
                            "Dosage": st.column_config.TextColumn("Instruction / Dosage"),
                            "Duration": st.column_config.TextColumn("Authorized Window"),
                            "Status": st.column_config.TextColumn("State")
                        },
                        hide_index=True
                    )
                else:
                    st.info("No active prescription tracked across current directories.")

            # Prescription History Section
            st.markdown("<h3 class='section-spacing'>📋 Expired & Completed Therapeutics History</h3>", unsafe_allow_html=True)
            with st.container():
                if not df_history.empty:
                    st.dataframe(
                        df_history,
                        use_container_width=True,
                        column_config={
                            "Prescription ID": st.column_config.TextColumn("Rx ID"),
                            "Patient Name": st.column_config.TextColumn("Target Patient"),
                            "Medicine Name": st.column_config.TextColumn("Pharmaceutical Compound"),
                            "Dosage": st.column_config.TextColumn("Instruction / Dosage"),
                            "Duration": st.column_config.TextColumn("Authorized Window"),
                            "Status": st.column_config.TextColumn("State")
                        },
                        hide_index=True
                    )
                else:
                    st.info("No completed pharmaceutical trajectories archived in indices.")

        with side_col:
            # Recent Prescription Activity Section
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Pharmaceutical Activity Stream</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 8px;'>", unsafe_allow_html=True)
                
                activities = [
                    {"time": "30 Mins Ago", "text": "New prescription loop activated for Sarah Jenkins (RX-78901 — Fluticasone Propionate)."},
                    {"time": "2 Hours Ago", "text": "Electronic refill request submitted by local pharmacy for Alexander Mercer (Lisinopril). Approval pending."},
                    {"time": "4 Hours Ago", "text": "Patient Elena Rostova marked compliant with Atorvastatin 20mg bedtime tracker sequence."},
                    {"time": "Yesterday", "text": "Amoxicillin therapeutic loop closed out successfully and moved to ledger history for Marcus Vance (RX-62104)."},
                    {"time": "2 Days Ago", "text": "Automated renewal alert generated for Metformin 500mg treatment block assigned to Marcus Vance."}
                ]
                
                for act in activities:
                    st.markdown(f"""
                        <div class="timeline-node">
                            <div class="timeline-time">{act['time']}</div>
                            <div class="timeline-text">{act['text']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as general_prescriptions_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Rx Management Pipeline: {str(general_prescriptions_error)}")

if __name__ == "__main__":
    main()

