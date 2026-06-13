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
    
    /* Critical Pathology Row Styling */
    .critical-report-box {
        background: rgba(239, 68, 68, 0.04);
        border: 1px solid rgba(239, 68, 68, 0.2);
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 12px;
        border-left: 4px solid #EF4444; /* Red Alert Border */
    }
    .critical-meta {
        display: flex;
        justify-content: space-between;
        margin-bottom: 4px;
    }
    .critical-patient {
        font-weight: 600;
        color: #FCA5A5;
        font-size: 0.95rem;
    }
    .critical-tag {
        font-size: 0.75rem;
        background: rgba(239, 68, 68, 0.2);
        color: #EF4444;
        padding: 2px 6px;
        border-radius: 4px;
        font-weight: 700;
        text-transform: uppercase;
    }
    .critical-details {
        font-size: 0.88rem;
        color: #E2E8F0;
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
def load_diagnostic_reports():
    """Generates synthetic data arrays modeling lab and screening registries."""
    reports_master = {
        "Report ID": ["REP-1049", "REP-1048", "REP-1047", "REP-1046", "REP-1045"],
        "Patient Name": ["Marcus Vance", "Alexander Mercer", "Elena Rostova", "Sarah Jenkins", "John Doe"],
        "Test Type": ["Comprehensive Lipid Panel", "24-Hour Holter Telemetry", "Fasting Plasma HbA1c", "Complete Blood Count (CBC)", "Basic Metabolic Panel"],
        "Report Date": ["Jun 12, 2026", "Jun 11, 2026", "Jun 11, 2026", "Jun 10, 2026", "Jun 09, 2026"],
        "Status": ["Critical Pending", "Completed", "Completed", "Completed", "Completed"]
    }
    return pd.DataFrame(reports_master)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage arrays
        df_reports = load_diagnostic_reports()
        
        # Query metrics parameters derived from static frame counts
        pending_count = len(df_reports[df_reports["Status"].str.contains("Pending")])
        completed_count = len(df_reports[df_reports["Status"] == "Completed"])
        critical_count = len(df_reports[df_reports["Status"] == "Critical Pending"])

        # 1. Page Title Header
        st.title("📋 Diagnostic Reports Control")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Appraise laboratory outcomes, track analytical telemetry pipelines, and isolate high-priority pathological warnings</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Report Summary Section (KPI Metrics Row)
        st.markdown("<h3 class='section-spacing'>📊 Diagnostic Queue Metrics</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Pending Verification</div>
                    <div class="kpi-value">{pending_count} Unsigned</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Completed (Current Cycle)</div>
                    <div class="kpi-value">{completed_count} Verified</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #EF4444;">
                    <div class="kpi-title">Critical Labs Tagged</div>
                    <div class="kpi-value">{critical_count} Alerting</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Total Active Records</div>
                    <div class="kpi-value">{len(df_reports)} Registered</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Available Reports Section
        st.markdown("<h3 class='section-spacing'>📥 Available Lab & Imaging Registers</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_reports.empty:
                st.dataframe(
                    df_reports,
                    use_container_width=True,
                    column_config={
                        "Report ID": st.column_config.TextColumn("ID Reference"),
                        "Patient Name": st.column_config.TextColumn("Patient Demographics"),
                        "Test Type": st.column_config.TextColumn("Diagnostic Modality / Panel"),
                        "Report Date": st.column_config.TextColumn("Compilation Date"),
                        "Status": st.column_config.TextColumn("Fulfillment Phase")
                    },
                    hide_index=True
                )
            else:
                st.info("No modern clinical reports located inside current working index sets.")

        # 4. Critical Reports & Activity Stream Twin Columns Layout
        split_col_left, split_col_right = st.columns(2, gap="large")

        with split_col_left:
            # Critical Reports Section
            st.markdown("<h3 class='section-spacing'>🚨 Critical Pathological Diagnostics</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                # Sample Critical Entry 1
                st.markdown("""
                    <div class="critical-report-box">
                        <div class="critical-meta">
                            <span class="critical-patient">Marcus Vance (PT-8844) — REP-1049</span>
                            <span class="critical-tag">Hyperlipidemia Alert</span>
                        </div>
                        <div class="critical-details">
                            <b>Comprehensive Lipid Panel:</b> Total Serum Cholesterol calculated at <span style="color: #F87171; font-weight:700;">264 mg/dL</span>. 
                            AI Engine maps downstream cardiovascular correlation index values outside baseline parameters. Immediate intervention advised.
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                # Sample Critical Entry 2
                st.markdown("""
                    <div class="critical-report-box" style="margin-bottom: 0;">
                        <div class="critical-meta">
                            <span class="critical-patient">Dmitri Volkov (PT-8846) — Archive Reference</span>
                            <span class="critical-tag">Renal Insufficiency</span>
                        </div>
                        <div class="critical-details">
                            <b>Basic Metabolic Panel:</b> Serum Creatinine checked at <span style="color: #F87171; font-weight:700;">2.4 mg/dL</span>. 
                            Glomerular Filtration Rate trendline matches continuous operational stage-3 progression metrics loop.
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)

        with split_col_right:
            # Recent Reports Activity Section
            st.markdown("<h3 class='section-spacing'>⏱️ Analytical Processing Stream</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 8px;'>", unsafe_allow_html=True)
                
                activities = [
                    {"time": "15 Mins Ago", "text": "Report REP-1049 (Lipid Panel) generated by automatic analyzer arrays and flagged critical."},
                    {"time": "1 Hour Ago", "text": "Dr. Helen Aris electronically countersigned and archived telemetry evaluation matrix REP-1048."},
                    {"time": "3 Hours Ago", "text": "Assay input validation finalized for report profile REP-1047 [Fasting Plasma HbA1c]."},
                    {"time": "Yesterday", "text": "Complete Blood Count validation dataset (REP-1046) released directly to patient application node."}
                ]
                
                for item in activities:
                    st.markdown(f"""
                        <div class="timeline-node">
                            <div class="timeline-time">{item['time']}</div>
                            <div class="timeline-text">{item['text']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as general_reports_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Reporting Ledgers: {str(general_reports_exception)}")

if __name__ == "__main__":
    main()