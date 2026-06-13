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
    
    /* Notification Alerts Layout styling */
    .alert-banner {
        border-left: 4px solid #06B6D4;
        background: rgba(15, 23, 42, 0.6);
        padding: 16px;
        border-radius: 8px;
        margin-bottom: 12px;
        border-top: 1px solid #1E293B;
        border-right: 1px solid #1E293B;
        border-bottom: 1px solid #1E293B;
    }
    .alert-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 4px;
    }
    .alert-title {
        font-weight: 600;
        font-size: 1rem;
        color: #F8FAFC;
    }
    .alert-time {
        font-size: 0.78rem;
        color: #64748B;
    }
    .alert-body {
        font-size: 0.88rem;
        color: #94A3B8;
        line-height: 1.4;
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
    </style>
""", unsafe_allow_html=True)


# ==========================================
# MOCK DATA GENERATION ENGINE
# ==========================================
def load_notification_data():
    """Generates synthetic, structured data frames for notification management."""
    appointments = [
        {"Title": "Upcoming Cardiology Consultation", "Time": "In 2 days (Nov 14, 09:30 AM)", "Body": "Your routine follow-up appointment with Dr. Helen Aris is confirmed. Telehealth link will activate 15 minutes prior to session."},
        {"Title": "Annual Physical Reschedule Request", "Time": "3 days ago", "Body": "Internal resource management updated your diagnostic timeline window. Confirm your availability parameters."}
    ]
    
    medications = [
        {"Title": "Morning Regimen Dispatched", "Time": "Today, 08:00 AM", "Body": "Take Lisinopril 10mg (1 Tablet) for Blood Pressure management baseline loop controls."},
        {"Title": "Evening Refill Advisory", "Time": "Yesterday, 09:30 PM", "Body": "Take Atorvastatin 20mg (1 Tablet). Note: Current inventory tracking indicates 4 daily dosages remaining. Automated refill authorized."}
    ]
    
    labs = [
        {"Title": "Lipid Profile Panel Released", "Time": "Yesterday, 02:15 PM", "Body": "Your blood work diagnostics from City General Lab are complete. AI analytics mapped an optimal trendline vector (LDL 95 mg/dL)."},
        {"Title": "ECG Telemetry Appraised", "Time": "Oct 28, 2026", "Body": "Continuous cardiovascular monitor inputs analyzed. Normal Sinus Rhythm confirmed by AI model evaluation."}
    ]
    
    emergencies = [
        {"Title": "Critical Environmental Allergy Warning", "Time": "Active — Regional Alert", "Body": "Local telemetry indicates an extreme spike in high airborne tree nut particulate density in your geo-location sector. Preemptive safety protocols advised."},
        {"Title": "System Security Access Logged", "Time": "Oct 30, 2026", "Body": "Your clinical electronic health records profile was accessed by certified partner Dr. Helen Aris for diagnostic processing authorization."}
    ]
    
    return appointments, medications, labs, emergencies


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage arrays
        appointments, medications, labs, emergencies = load_notification_data()

        # 1. Page Title Header
        st.title("🔔 Notifications")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Real-time AI diagnostic alerts, prescription schedules, and clinical telemetry updates</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Notification Summary Section (KPI Metrics Row)
        st.markdown("<h3 class='section-spacing'>📊 Live Activity Ledger Summary</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left: 5px solid #38BDF8;">
                    <div class="kpi-title">Appointments</div>
                    <div class="kpi-value">{len(appointments)} Alerts</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left: 5px solid #A78BFA;">
                    <div class="kpi-title">Medication Reminders</div>
                    <div class="kpi-value">{len(medications)} Pending</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left: 5px solid #10B981;">
                    <div class="kpi-title">Lab Reports</div>
                    <div class="kpi-value">{len(labs)} New</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left: 5px solid #F43F5E;">
                    <div class="kpi-title">Emergency Signals</div>
                    <div class="kpi-value">{len(emergencies)} Active</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Core Notification Stream Grid split into twin structural columns
        st.markdown("<h3 class='section-spacing'>💬 Live System Notification Broadcasts</h3>", unsafe_allow_html=True)
        
        col_left, col_right = st.columns(2, gap="large")
        
        with col_left:
            # Emergency Alert Section
            st.markdown("<h4>🚨 Emergency & System Integrity Signals</h4>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                for item in emergencies:
                    st.markdown(f"""
                        <div class="alert-banner" style="border-left-color: #F43F5E; background: rgba(244, 63, 94, 0.04);">
                            <div class="alert-header">
                                <div class="alert-title" style="color: #FDA4AF;">{item['Title']}</div>
                                <div class="alert-time">{item['Time']}</div>
                            </div>
                            <div class="alert-body">{item['Body']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
                
            # Appointment Reminder Section
            st.markdown("<h4>📅 Consultation & Clinic Schedules</h4>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                for item in appointments:
                    st.markdown(f"""
                        <div class="alert-banner" style="border-left-color: #38BDF8;">
                            <div class="alert-header">
                                <div class="alert-title">{item['Title']}</div>
                                <div class="alert-time">{item['Time']}</div>
                            </div>
                            <div class="alert-body">{item['Body']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

        with col_right:
            # Medicine Reminder Section
            st.markdown("<h4>💊 Pharmacotherapy Schedule Loop</h4>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                for item in medications:
                    st.markdown(f"""
                        <div class="alert-banner" style="border-left-color: #A78BFA;">
                            <div class="alert-header">
                                <div class="alert-title">{item['Title']}</div>
                                <div class="alert-time">{item['Time']}</div>
                            </div>
                            <div class="alert-body">{item['Body']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
                
            # Lab Report Notifications Section
            st.markdown("<h4>🔬 Diagnostic Lab Reports Availability</h4>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                for item in labs:
                    st.markdown(f"""
                        <div class="alert-banner" style="border-left-color: #10B981;">
                            <div class="alert-header">
                                <div class="alert-title">{item['Title']}</div>
                                <div class="alert-time">{item['Time']}</div>
                            </div>
                            <div class="alert-body">{item['Body']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as notify_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Broadcast Notification Framework: {str(notify_exception)}")

if __name__ == "__main__":
    main()