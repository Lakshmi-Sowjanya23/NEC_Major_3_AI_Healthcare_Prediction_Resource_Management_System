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
    
    /* Report Insights Observation Box */
    .insight-node {
        background: rgba(30, 41, 59, 0.3);
        border: 1px solid #1E293B;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }
    .insight-title {
        font-weight: 600;
        color: #38BDF8;
        font-size: 0.92rem;
        margin-bottom: 4px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .insight-text {
        font-size: 0.88rem;
        color: #94A3B8;
        line-height: 1.5;
    }
    
    /* Activity Timeline Node Styling */
    .activity-node {
        border-left: 2px solid #1E293B;
        padding-left: 16px;
        position: relative;
        padding-bottom: 18px;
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
def load_reports_manifest_data():
    """Generates synthetic documentation registries modeling analytical file artifacts."""
    report_records = {
        "Report ID": ["REP-2026-001", "REP-2026-002", "REP-2026-003", "REP-2026-004", "REP-2026-005", "REP-2026-006"],
        "Report Name": ["Epidemiological Outbreak Analysis", "Q2 Patient Discharge & Recovery Index", "Real-time Bed Occupancy Matrix", "Departmental Asset Utilization Audit", "AI Predictive Model Validation Review", "Weekly Clinic Throughput Summary"],
        "Generated Date": ["Jun 11, 2026", "Jun 10, 2026", "Jun 09, 2026", "Jun 07, 2026", "Jun 04, 2026", "Jun 01, 2026"],
        "Category": ["Clinical / Disease", "Operational Recovery", "Infrastructure Occupancy", "Resource Performance", "AI Analytics", "Operational Recovery"],
        "Status": ["Ready (PDF)", "Ready (Excel)", "Live Sync Active", "Archived", "Ready (PDF)", "Archived"]
    }
    return pd.DataFrame(report_records)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage administrative report registry dataframe
        df_reports = load_reports_manifest_data()
        
        # Calculate dynamic index aggregates for metrics sections
        disease_reports = len(df_reports[df_reports["Category"] == "Clinical / Disease"]) + 14
        recovery_reports = len(df_reports[df_reports["Category"] == "Operational Recovery"]) + 32
        occupancy_reports = len(df_reports[df_reports["Category"] == "Infrastructure Occupancy"]) + 19
        performance_reports = len(df_reports[df_reports["Category"] == "Resource Performance"]) + 25

        # 1. Page Title Header
        st.title("📋 Enterprise System Reports")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Access generated documentation archives, evaluate operational data footprints, and extract institutional summaries</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Metrics Row
        st.markdown("<h3 class='section-spacing'>📊 Archive Volume Telemetry</h3>", unsafe_allow_html=True)
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Disease Reports</div>
                    <div class="kpi-value">{disease_reports} Available</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Recovery Reports</div>
                    <div class="kpi-value">{recovery_reports} Compiled</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Occupancy Reports</div>
                    <div class="kpi-value">{occupancy_reports} Tracked</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Performance Reports</div>
                    <div class="kpi-value">{performance_reports} Logged</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Available Reports Document Management Grid Directory
        st.markdown("<h3 class='section-spacing'>📋 Systemic Document Management Center</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_reports.empty:
                st.dataframe(
                    df_reports,
                    use_container_width=True,
                    column_config={
                        "Report ID": st.column_config.TextColumn("Report Code ID"),
                        "Report Name": st.column_config.TextColumn("Document Title Header"),
                        "Generated Date": st.column_config.TextColumn("Compilation Date"),
                        "Category": st.column_config.TextColumn("Operational Classification"),
                        "Status": st.column_config.TextColumn("File State Access Line")
                    },
                    hide_index=True
                )
            else:
                st.info("Zero operational file archives mapped inside current documentation index nodes.")

        # 4. Recent Generation Activity vs Report Insights Layout Split
        st.markdown("<h3 class='section-spacing'>⚡ Report Generation Activity & Strategic Insight Summary</h3>", unsafe_allow_html=True)
        layout_left, layout_right = st.columns(2, gap="large")

        with layout_left:
            st.markdown("#### ⏱️ Recent Report Compilation History")
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                recent_activity = [
                    {"time": "25 Minutes Ago", "detail": "Report REP-2026-001 (Epidemiological Outbreak) exported to directory as PDF by user Admin_Sec_04."},
                    {"time": "2 Hours Ago", "detail": "Automated system cron job triggered compilation loop for REP-2026-003 (Real-time Bed Occupancy)."},
                    {"time": "Yesterday", "detail": "System completed deep archival compression protocols for performance matrix registers from Q1."},
                    {"time": "3 Days Ago", "detail": "Dr. Helen Aris requested analytical review dataset sync on AI Model Validation variables."}
                ]
                
                for act in recent_activity:
                    st.markdown(f"""
                        <div class="activity-node">
                            <div class="activity-time">{act['time']}</div>
                            <div class="activity-detail">{act['detail']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

        with layout_right:
            st.markdown("#### 💡 Synthesized Report Observations")
            with st.container():
                st.markdown("<div class='dashboard-card' style='height: 295px; overflow-y: auto;'>", unsafe_allow_html=True)
                
                observations_list = [
                    {
                        "icon": "📈",
                        "title": "Outpatient Expansion Indicators",
                        "text": "Cross-referencing weekly clinical summaries reveals a consistent 4% increase in outpatient throughput cycles. Administrative teams should ensure corresponding check-in allocation queues match."
                    },
                    {
                        "icon": "🤖",
                        "title": "Predictive Drift Metric Safety",
                        "text": "The validation review report verifies that automated resource allocation forecasting weights maintain an optimized MAPE margin below 6%. The AI inference platform remains stable."
                    },
                    {
                        "icon": "🔒",
                        "title": "Encrypted Compliance Audit Checked",
                        "text": "All document states classified as Ready comply with local hospital data protection guidelines. Distributed network structures safely manage patient identities."
                    }
                ]
                
                for obs in observations_list:
                    st.markdown(f"""
                        <div class="insight-node">
                            <div class="insight-title">
                                <span>{obs['icon']}</span>
                                <span>{obs['title']}</span>
                            </div>
                            <div class="insight-text">{obs['text']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as report_management_runtime_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Administrative Document Registry: {str(report_management_runtime_error)}")

if __name__ == "__main__":
    main()