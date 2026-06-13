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
    """Generates synthetic, structured data frames for scheduling timelines."""
    # Upcoming Appointments Data
    upcoming_data = {
        "Appointment ID": ["APT-2049", "APT-2102"],
        "Doctor Name": ["Dr. Helen Aris", "Dr. Marcus Vance"],
        "Department": ["Cardiology", "Neurology"],
        "Date": ["Nov 14, 2026", "Dec 02, 2026"],
        "Time": ["09:30 AM", "11:15 AM"],
        "Status": ["Confirmed", "AI Scheduled"]
    }
    
    # Completed/History Appointments Data
    history_data = {
        "Appointment ID": ["APT-1982", "APT-1871", "APT-1744"],
        "Doctor Name": ["Dr. Helen Aris", "Dr. Sarah Jenkins", "Dr. Helen Aris"],
        "Department": ["Cardiology", "General Medicine", "Cardiology"],
        "Date": ["Oct 12, 2026", "Sep 24, 2026", "Aug 11, 2026"],
        "Time": ["02:00 PM", "10:00 AM", "11:30 AM"],
        "Status": ["Completed", "Completed", "Completed"]
    }
    
    return pd.DataFrame(upcoming_data), pd.DataFrame(history_data)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Initialize internal static database parameters
        df_upcoming, df_history = load_appointment_data()

        # 1. Page Title Header
        st.title("📅 Appointments")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Coordinate medical visits, check booking logs, and review historic consultation reports</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Appointment Summary Section (KPI Metrics Row)
        st.markdown("<h3 class='section-spacing'>📊 Clinical Schedule Summary</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3 = st.columns(3)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Upcoming Appointments</div>
                    <div class="kpi-value">{len(df_upcoming)} Active</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Completed Appointments</div>
                    <div class="kpi-value">{len(df_history)} Total</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #64748B;">
                    <div class="kpi-title">Cancelled Appointments</div>
                    <div class="kpi-value">0 Record</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Upcoming Appointments Section
        st.markdown("<h3 class='section-spacing'>⏳ Pending & Confirmed Consultations</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_upcoming.empty:
                st.dataframe(
                    df_upcoming,
                    use_container_width=True,
                    column_config={
                        "Appointment ID": st.column_config.TextColumn("ID Reference"),
                        "Doctor Name": st.column_config.TextColumn("Assigned Practitioner"),
                        "Department": st.column_config.TextColumn("Specialization Clinic"),
                        "Date": st.column_config.TextColumn("Calendar Date"),
                        "Time": st.column_config.TextColumn("Scheduled Window"),
                        "Status": st.column_config.TextColumn("Process State")
                    },
                    hide_index=True
                )
            else:
                st.info("No upcoming medical appointments found for this account baseline.")

        # 4. Appointment History Section
        st.markdown("<h3 class='section-spacing'>📋 Archived Historical Check-ins</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_history.empty:
                st.dataframe(
                    df_history,
                    use_container_width=True,
                    column_config={
                        "Appointment ID": st.column_config.TextColumn("ID Reference"),
                        "Doctor Name": st.column_config.TextColumn("Assigned Practitioner"),
                        "Department": st.column_config.TextColumn("Specialization Clinic"),
                        "Date": st.column_config.TextColumn("Calendar Date"),
                        "Time": st.column_config.TextColumn("Scheduled Window"),
                        "Status": st.column_config.TextColumn("Process State")
                    },
                    hide_index=True
                )
            else:
                st.info("No historical appointment entries registered.")

    except Exception as appointment_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Scheduling Framework: {str(appointment_exception)}")

if __name__ == "__main__":
    main()