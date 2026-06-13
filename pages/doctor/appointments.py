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
def load_appointment_data():
    """Generates synthetic, structured data frames for clinical schedules."""
    # Today's Appointments Dataset
    todays_data = {
        "Appointment ID": ["APT-4011", "APT-4012", "APT-4015", "APT-4019"],
        "Patient Name": ["Alexander Mercer", "Elena Rostova", "John Doe", "Jane Smith"],
        "Date": ["Jun 12, 2026", "Jun 12, 2026", "Jun 12, 2026", "Jun 12, 2026"],
        "Time": ["09:30 AM", "10:15 AM", "11:00 AM", "02:30 PM"],
        "Department": ["Cardiology", "Cardiology", "General Medicine", "Cardiology"],
        "Status": ["Confirmed", "Confirmed", "Pending", "Confirmed"]
    }
    
    # Historical/Completed Appointments Dataset
    history_data = {
        "Appointment ID": ["APT-3951", "APT-3912", "APT-3884"],
        "Patient Name": ["Marcus Vance", "Sarah Jenkins", "Robert Chen"],
        "Date": ["Jun 11, 2026", "Jun 10, 2026", "Jun 08, 2026"],
        "Time": ["11:30 AM", "03:00 PM", "09:00 AM"],
        "Department": ["Cardiology", "General Medicine", "Cardiology"],
        "Status": ["Completed", "Completed", "Completed"]
    }
    
    return pd.DataFrame(todays_data), pd.DataFrame(history_data)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage arrays
        df_todays, df_history = load_appointment_data()

        # 1. Page Title Header
        st.title("📅 Doctor Appointments")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Manage clinical queues, triage incoming consultation pipelines, and review archived visit metrics</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Appointment Summary Section (KPI Metrics Row)
        st.markdown("<h3 class='section-spacing'>📊 Practice Metrics Summary</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Today's Appointments</div>
                    <div class="kpi-value">{len(df_todays)} Scheduled</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Completed (Recent)</div>
                    <div class="kpi-value">{len(df_history)} Verified</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            pending_count = len(df_todays[df_todays["Status"] == "Pending"])
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Pending Action</div>
                    <div class="kpi-value">{pending_count} Awaiting</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #64748B;">
                    <div class="kpi-title">Cancelled (Cycle)</div>
                    <div class="kpi-value">0 Logs</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Today's Appointments Section
        st.markdown("<h3 class='section-spacing'>⚡ Active Clinical Operations Queue</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_todays.empty:
                st.dataframe(
                    df_todays,
                    use_container_width=True,
                    column_config={
                        "Appointment ID": st.column_config.TextColumn("ID Reference"),
                        "Patient Name": st.column_config.TextColumn("Patient Profile"),
                        "Date": st.column_config.TextColumn("Calendar Date"),
                        "Time": st.column_config.TextColumn("Allotted Window"),
                        "Department": st.column_config.TextColumn("Clinic Department"),
                        "Status": st.column_config.TextColumn("Process State")
                    },
                    hide_index=True
                )
            else:
                st.info("No active appointments registered for the current operational cycle.")

        # 4. Appointment History Section
        st.markdown("<h3 class='section-spacing'>📋 Historic Consultation Archives</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_history.empty:
                st.dataframe(
                    df_history,
                    use_container_width=True,
                    column_config={
                        "Appointment ID": st.column_config.TextColumn("ID Reference"),
                        "Patient Name": st.column_config.TextColumn("Patient Profile"),
                        "Date": st.column_config.TextColumn("Calendar Date"),
                        "Time": st.column_config.TextColumn("Allotted Window"),
                        "Department": st.column_config.TextColumn("Clinic Department"),
                        "Status": st.column_config.TextColumn("Process State")
                    },
                    hide_index=True
                )
            else:
                st.info("No completed session registries located in historic log directories.")

    except Exception as appointment_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Scheduling Framework: {str(appointment_exception)}")

if __name__ == "__main__":
    main()