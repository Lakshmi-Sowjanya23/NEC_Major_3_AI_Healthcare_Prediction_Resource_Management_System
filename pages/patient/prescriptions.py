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
    
    /* Reminder Alert Box Layout */
    .reminder-box {
        background: rgba(6, 182, 212, 0.06);
        border: 1px solid rgba(6, 182, 212, 0.2);
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
    }
    .reminder-time {
        color: #06B6D4;
        font-weight: 700;
        font-size: 1.1rem;
        min-width: 100px;
    }
    .reminder-details {
        color: #E2E8F0;
        margin-left: 15px;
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
def load_prescription_data():
    """Generates synthetic, structured data frames for pharmaceutical management."""
    # Active Prescriptions Dataset
    active_meds = {
        "Prescription ID": ["RX-77412", "RX-77413", "RX-75210"],
        "Doctor Name": ["Dr. Helen Aris", "Dr. Helen Aris", "Dr. Sarah Jenkins"],
        "Medicine Name": ["Lisinopril 10mg", "Atorvastatin 20mg", "Fluticasone Propionate"],
        "Dosage": ["1 Tablet daily", "1 Tablet at bedtime", "2 Sprays each nostril"],
        "Duration": ["30 Days (Refillable)", "90 Days (Refillable)", "30 Days"],
        "Status": ["Active", "Active", "Active"]
    }
    
    # Historical/Completed Prescriptions Dataset
    history_meds = {
        "Prescription ID": ["RX-62104", "RX-59821"],
        "Doctor Name": ["Dr. Marcus Vance", "Dr. Sarah Jenkins"],
        "Medicine Name": ["Amoxicillin 500mg", "Cetirizine 10mg"],
        "Dosage": ["1 Capsule 3x daily", "1 Tablet daily"],
        "Duration": ["10 Days (Course Ended)", "30 Days (Course Ended)"],
        "Status": ["Completed", "Completed"]
    }
    
    return pd.DataFrame(active_meds), pd.DataFrame(history_meds)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage arrays
        df_active, df_history = load_prescription_data()

        # 1. Page Title Header
        st.title("💊 Prescriptions")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Monitor active pharmacotherapy treatments, order verified refills, and review medication alerts</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Prescription Summary Section (KPI Metrics Row)
        st.markdown("<h3 class='section-spacing'>📊 Pharmacotherapy Metrics Summary</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Active Prescriptions</div>
                    <div class="kpi-value">{len(df_active)} Regimens</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Completed Courses</div>
                    <div class="kpi-value">{len(df_history)} Closed</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            total_meds = len(df_active) + len(df_history)
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Total Unique Medicines</div>
                    <div class="kpi-value">{total_meds} Documented</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Refills Remaining</div>
                    <div class="kpi-value">4 Authorized</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Active Prescriptions Section
        st.markdown("<h3 class='section-spacing'>⚡ Active Clinical Medication Regimens</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_active.empty:
                st.dataframe(
                    df_active,
                    use_container_width=True,
                    column_config={
                        "Prescription ID": st.column_config.TextColumn("Rx Reference ID"),
                        "Doctor Name": st.column_config.TextColumn("Prescribing Clinician"),
                        "Medicine Name": st.column_config.TextColumn("Pharmaceutical Nomenclature"),
                        "Dosage": st.column_config.TextColumn("Instruction / Dosage"),
                        "Duration": st.column_config.TextColumn("Authorized Duration"),
                        "Status": st.column_config.TextColumn("Fulfillment State")
                    },
                    hide_index=True
                )
            else:
                st.info("No active prescription records tracked on this account system.")

        # 4. Medication Reminder Section
        st.markdown("<h3 class='section-spacing'>⏰ Personalized AI Medication Schedule Reminders</h3>", unsafe_allow_html=True)
        with st.container():
            st.markdown("""
                <div class="dashboard-card" style="padding: 20px;">
                    <div class="reminder-box">
                        <div class="reminder-time">☀️ 08:00 AM</div>
                        <div class="reminder-details">
                            <b>Lisinopril 10mg</b> — 1 Tablet with water before food intake.<br>
                            <span style="color: #94A3B8; font-size: 0.85rem;">Target Vector: Blood Pressure Regulation Control Loop</span>
                        </div>
                    </div>
                    <div class="reminder-box" style="border-left-color: rgba(167, 139, 250, 0.4);">
                        <div class="reminder-time" style="color: #A78BFA;">👃 09:00 AM</div>
                        <div class="reminder-details">
                            <b>Fluticasone Propionate</b> — 2 Sprays per nostril.<br>
                            <span style="color: #94A3B8; font-size: 0.85rem;">Target Vector: Seasonal Rhinopathy Histamine Barrier Modulation</span>
                        </div>
                    </div>
                    <div class="reminder-box" style="border-left-color: rgba(56, 189, 248, 0.4); margin-bottom: 0;">
                        <div class="reminder-time" style="color: #38BDF8;">🌙 09:30 PM</div>
                        <div class="reminder-details">
                            <b>Atorvastatin 20mg</b> — 1 Tablet with or without diet.<br>
                            <span style="color: #94A3B8; font-size: 0.85rem;">Target Vector: Endogenous Cholesterol Synthesis Prevention</span>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        # 5. Prescription History Section
        st.markdown("<h3 class='section-spacing'>📋 Archived / Historical Pharmaceuticals Ledger</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_history.empty:
                st.dataframe(
                    df_history,
                    use_container_width=True,
                    column_config={
                        "Prescription ID": st.column_config.TextColumn("Rx Reference ID"),
                        "Doctor Name": st.column_config.TextColumn("Prescribing Clinician"),
                        "Medicine Name": st.column_config.TextColumn("Pharmaceutical Nomenclature"),
                        "Dosage": st.column_config.TextColumn("Instruction / Dosage"),
                        "Duration": st.column_config.TextColumn("Authorized Duration"),
                        "Status": st.column_config.TextColumn("Fulfillment State")
                    },
                    hide_index=True
                )
            else:
                st.info("No completed pharmaceutical trajectories archived in database indices.")

    except Exception as Rx_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Rx Delivery Pipeline: {str(Rx_exception)}")

if __name__ == "__main__":
    main()