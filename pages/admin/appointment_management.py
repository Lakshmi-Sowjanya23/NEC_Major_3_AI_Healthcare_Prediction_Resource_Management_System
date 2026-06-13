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
    
    /* Pending Scheduling Alert Banners */
    .pending-banner {
        background: rgba(245, 158, 11, 0.04);
        border: 1px solid rgba(245, 158, 11, 0.2);
        border-left: 4px solid #F59E0B;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 12px;
    }
    .pending-header {
        display: flex;
        justify-content: space-between;
        font-weight: 600;
        color: #FBBF24;
        font-size: 0.95rem;
        margin-bottom: 4px;
    }
    .pending-text {
        font-size: 0.88rem;
        color: #E2E8F0;
    }
    
    /* Activity Stream Timeline Node Styling */
    .activity-node {
        border-left: 2px solid #1E293B;
        padding-left: 16px;
        position: relative;
        padding-bottom: 14px;
    }
    .activity-node::before {
        content: '';
        position: absolute;
        left: -5px;
        top: 5px;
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
    .activity-detail {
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
def load_appointment_management_data():
    """Generates synthetic historical registries for cross-departmental booking coordination."""
    booking_records = {
        "Appointment ID": ["APT-4011", "APT-4012", "APT-4013", "APT-4014", "APT-4015", "APT-4016"],
        "Patient Name": ["Alexander Mercer", "Elena Rostova", "Marcus Vance", "Sarah Jenkins", "John Doe", "Jane Smith"],
        "Doctor Name": ["Dr. Helen Aris", "Dr. Helen Aris", "Dr. Marcus Vance", "Dr. Sarah Jenkins", "Dr. Jonathan Reed", "Dr. Helen Aris"],
        "Department": ["Cardiology", "Cardiology", "Neurology", "General Medicine", "Endocrinology", "Cardiology"],
        "Date": ["Jun 12, 2026", "Jun 12, 2026", "Jun 13, 2026", "Jun 13, 2026", "Jun 14, 2026", "Jun 15, 2026"],
        "Status": ["Completed", "Completed", "Pending", "Confirmed", "Pending", "Cancelled"]
    }
    return pd.DataFrame(booking_records)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage administration scheduling dataset
        df_appointments = load_appointment_management_data()
        
        # Sub-isolate structural frames dynamically
        df_pending_filter = df_appointments[df_appointments["Status"] == "Pending"]
        
        # Calculate matrix counters for metric cards
        total_bookings = len(df_appointments) + 2450  # Operational baseline offset
        pending_bookings = len(df_pending_filter) + 12
        completed_bookings = len(df_appointments[df_appointments["Status"] == "Completed"]) + 1840
        cancelled_bookings = len(df_appointments[df_appointments["Status"] == "Cancelled"]) + 98

        # 1. Page Title Header
        st.title("📅 Administrative Appointment Management")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Audit clinic consultation calendars, manage queue pipelines, and process pending scheduling triage actions</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Metrics Row
        st.markdown("<h3 class='section-spacing'>📊 System Scheduling Matrix</h3>", unsafe_allow_html=True)
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Total Processed Bookings</div>
                    <div class="kpi-value">{total_bookings:,} Lifetime</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Awaiting Verification</div>
                    <div class="kpi-value">{pending_bookings} Pending</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Flipped & Completed</div>
                    <div class="kpi-value">{completed_bookings:,} Closed</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #64748B;">
                    <div class="kpi-title">Cancelled Cycle Rates</div>
                    <div class="kpi-value">{cancelled_bookings} Voided</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Appointment Records Master Table
        st.markdown("<h3 class='section-spacing'>📋 Master Strategic Scheduling Log</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_appointments.empty:
                st.dataframe(
                    df_appointments,
                    use_container_width=True,
                    column_config={
                        "Appointment ID": st.column_config.TextColumn("ID Reference"),
                        "Patient Name": st.column_config.TextColumn("Target Patient Identity"),
                        "Doctor Name": st.column_config.TextColumn("Assigned Practitioner"),
                        "Department": st.column_config.TextColumn("Clinical Assignment"),
                        "Date": st.column_config.TextColumn("Scheduled Calendar Date"),
                        "Status": st.column_config.TextColumn("Routing Phase State")
                    },
                    hide_index=True
                )
            else:
                st.info("Zero active consultation tracks located inside system indices.")

        # 4. Pending Approvals vs Recent Activity Splits Grid Layout
        layout_left, layout_right = st.columns(2, gap="large")

        with layout_left:
            st.markdown("<h3 class='section-spacing'>⏳ Pending Capacity Allocations Triage</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                if not df_pending_filter.empty:
                    for _, appt in df_pending_filter.iterrows():
                        st.markdown(f"""
                            <div class="pending-banner">
                                <div class="pending-header">
                                    <span>{appt['Patient Name']} ➔ {appt['Doctor Name']}</span>
                                    <span>{appt['Date']}</span>
                                </div>
                                <div class="pending-text">
                                    Appointment <b>{appt['Appointment ID']}</b> submitted for <b>{appt['Department']}</b> requires slot matrix alignment authorization.
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                else:
                    st.success("✅ Scheduling pipeline optimized. Zero unallocated booking requests pending.")
                    
                st.markdown("</div>", unsafe_allow_html=True)

        with layout_right:
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Scheduling Activity Audit</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 10px;'>", unsafe_allow_html=True)
                
                recent_updates = [
                    {"time": "8 Minutes Ago", "detail": "Booking APT-4011 modified status marker to 'Completed' post-consultation verify loop."},
                    {"time": "32 Minutes Ago", "detail": "User Jane Smith processed cancellation sequence for route APT-4016 (Reason: Patient conflicts)."},
                    {"time": "2 Hours Ago", "detail": "New digital portal check-in registered for Elena Rostova under slot profile APT-4012."},
                    {"time": "4 Hours Ago", "detail": "Dr. Sarah Jenkins approved calendar availability adjustments for entry route APT-4014."}
                ]
                
                for node in recent_updates:
                    st.markdown(f"""
                        <div class="activity-node">
                            <div class="activity-time">{node['time']}</div>
                            <div class="activity-detail">{node['detail']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as appointment_management_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Administrative Calendar Directories: {str(appointment_management_error)}")

if __name__ == "__main__":
    main()