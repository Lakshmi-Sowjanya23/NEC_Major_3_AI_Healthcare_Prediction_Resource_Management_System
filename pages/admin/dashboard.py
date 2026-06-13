import streamlit as st
import pandas as pd
import plotly.graph_objects as go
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
        padding: 22px;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.4);
    }
    
    /* KPI Metric Cards */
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
    
    /* Quick Access Action Grid Cards */
    .quick-access-card {
        background: #111827;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 16px;
        text-align: center;
        transition: transform 0.2s, border-color 0.2s;
        cursor: pointer;
        margin-bottom: 15px;
    }
    .quick-access-card:hover {
        border-color: #06B6D4;
        transform: translateY(-2px);
    }
    .quick-icon {
        font-size: 1.8rem;
        margin-bottom: 8px;
    }
    .quick-title {
        color: #F1F5F9;
        font-size: 0.9rem;
        font-weight: 600;
    }
    
    /* System Live Logs Stream Activity */
    .activity-item {
        border-left: 2px solid #1E293B;
        padding-left: 16px;
        position: relative;
        padding-bottom: 16px;
    }
    .activity-item::before {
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
    .activity-text {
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
    </style>
""", unsafe_allow_html=True)


# ==========================================
# MOCK DATA GENERATION ENGINE
# ==========================================
def load_hospital_metrics_data():
    """Generates synthetic resource telemetry data arrays for the central overview charts."""
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    icu_occupancy = [78, 82, 85, 89, 92, 84, 81]
    general_ward = [65, 68, 72, 70, 74, 69, 64]
    return days, icu_occupancy, general_ward


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage analytics data
        days, icu_occupancy, general_ward = load_hospital_metrics_data()

        # 1. Welcome Section & Title Header
        st.title("🏢 Admin Dashboard")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Hospital Operations & Enterprise AI Resource Management System Command Center</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. KPI Metrics Cards Section
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Total Patients</div>
                    <div class="kpi-value">1,284 Active</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Total Staff Doctors</div>
                    <div class="kpi-value">46 Verified</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Bed Occupancy Rate</div>
                    <div class="kpi-value">84.2% Peak</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Resource Utilization</div>
                    <div class="kpi-value">91.6% Optimal</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Hospital Overview & Analytics Section
        st.markdown("<h3 class='section-spacing'>📊 Hospital Infrastructure Capacity Overview</h3>", unsafe_allow_html=True)
        
        graph_col, list_col = st.columns([3, 2], gap="large")
        
        with graph_col:
            with st.container():
                # Plotly Trace Mapping for Bed Management Trends
                fig = go.Figure()
                fig.add_trace(go.Bar(x=days, y=icu_occupancy, name="ICU Track (%)", marker_color='#06B6D4'))
                fig.add_trace(go.Bar(x=days, y=general_ward, name="General Ward (%)", marker_color='#10B981'))
                
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    margin=dict(l=20, r=20, t=10, b=20),
                    height=320,
                    barmode='group',
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color="#94A3B8")),
                    xaxis=dict(showgrid=False, tickfont=dict(color='#94A3B8')),
                    yaxis=dict(showgrid=True, gridcolor='#1E293B', tickfont=dict(color='#94A3B8'), range=[0, 100])
                )
                
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
                st.markdown("</div>", unsafe_allow_html=True)

        with list_col:
            # Recent Activity Section
            st.markdown("<h4 style='margin-top: 0;'>⏱️ Enterprise System Activity Feed</h4>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 5px;'>", unsafe_allow_html=True)
                
                activities = [
                    {"time": "05 Mins Ago", "text": "AI Allocation Protocol optimized Ventilator routing assignments for ICU Floor 3."},
                    {"time": "22 Mins Ago", "text": "Urgent Bed Allocation completed successfully for Patient Ref PT-9011."},
                    {"time": "1 Hour Ago", "text": "New Practitioner credentials uploaded and authorized for Surgery Ward."},
                    {"time": "3 Hours Ago", "text": "Predictive Forecasting models successfully updated from recent clinical logs."},
                    {"time": "Yesterday", "text": "System Backup completed across all encrypted node networks."}
                ]
                
                for act in activities:
                    st.markdown(f"""
                        <div class="activity-item">
                            <div class="activity-time">{act['time']}</div>
                            <div class="activity-text">{act['text']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

        # 4. Quick Access Interface Matrix Grid
        st.markdown("<h3 class='section-spacing'>⚡ Core Portal Quick Access Channels</h3>", unsafe_allow_html=True)
        
        qa_col1, qa_col2, qa_col3, qa_col4 = st.columns(4)
        qa_col5, qa_col6, qa_col7, qa_col8 = st.columns(4)
        
        with qa_col1:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">👥</div><div class="quick-title">Patient Management</div></div>', unsafe_allow_html=True)
        with qa_col2:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">🩺</div><div class="quick-title">Doctor Management</div></div>', unsafe_allow_html=True)
        with qa_col3:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">📅</div><div class="quick-title">Appointment Management</div></div>', unsafe_allow_html=True)
        with qa_col4:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">🛏️</div><div class="quick-title">Bed Management</div></div>', unsafe_allow_html=True)
            
        with qa_col5:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">🧪</div><div class="quick-title">Resource Management</div></div>', unsafe_allow_html=True)
        with qa_col6:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">🔮</div><div class="quick-title">Forecasting</div></div>', unsafe_allow_html=True)
        with qa_col7:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">📊</div><div class="quick-title">Analytics</div></div>', unsafe_allow_html=True)
        with qa_col8:
            st.markdown('<div class="quick-access-card"><div class="quick-icon">📋</div><div class="quick-title">Reports</div></div>', unsafe_allow_html=True)

    except Exception as admin_dashboard_error:
        st.error(f"⚠️ Enterprise App Engine interruption detected inside Dashboard: {str(admin_dashboard_error)}")

if __name__ == "__main__":
    main()