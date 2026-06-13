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
    
    /* ICU Status Custom Banners */
    .icu-banner {
        background: rgba(6, 182, 212, 0.03);
        border: 1px solid rgba(6, 182, 212, 0.15);
        border-left: 4px solid #06B6D4;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 12px;
    }
    .icu-header {
        display: flex;
        justify-content: space-between;
        font-weight: 600;
        color: #22D3EE;
        font-size: 0.95rem;
        margin-bottom: 4px;
    }
    .icu-text {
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
def load_bed_management_data():
    """Generates synthetic registries modeling real-time hospital bed allocation vectors."""
    bed_records = {
        "Bed ID": ["BED-A101", "BED-A102", "BED-B201", "BED-ICU1", "BED-ICU2", "BED-B202"],
        "Ward": ["Ward A (Floor 1)", "Ward A (Floor 1)", "Ward B (Floor 2)", "ICU (Floor 3)", "ICU (Floor 3)", "Ward B (Floor 2)"],
        "Bed Type": ["General Admission", "General Admission", "Semi-Private", "Intensive Care Unit", "Intensive Care Unit", "Semi-Private"],
        "Patient Name": ["Marcus Vance", "Elena Rostova", "Alexander Mercer", "Sarah Jenkins", "— [Unallocated] —", "John Doe"],
        "Status": ["Occupied", "Occupied", "Occupied", "Occupied", "Available", "Occupied"]
    }
    return pd.DataFrame(bed_records)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage administrative structural frame
        df_beds = load_bed_management_data()
        
        # Sub-isolate structural data frames dynamically
        df_icu_beds = df_beds[df_beds["Bed Type"] == "Intensive Care Unit"]
        
        # Compute specific resource counters derived from matrix arrays
        total_beds = 150  # Global baseline representation asset
        occupied_beds = len(df_beds[df_beds["Status"] == "Occupied"]) + 112
        available_beds = total_beds - occupied_beds
        icu_available = len(df_icu_beds[df_icu_beds["Status"] == "Available"]) + 4

        # 1. Page Title Header
        st.title("🛏️ Infrastructure Bed Management")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Coordinate localized hospital logistics registries, optimize clinical bed deployment cycles, and track acute care unit availability parameters</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Metrics Row
        st.markdown("<h3 class='section-spacing'>📊 Live Asset Telemetry Matrix</h3>", unsafe_allow_html=True)
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Total Active Assets</div>
                    <div class="kpi-value">{total_beds} Units</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Occupied Beds Ledger</div>
                    <div class="kpi-value">{occupied_beds} Engaged</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Available Clean Logistics</div>
                    <div class="kpi-value">{available_beds} Vacant</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">ICU Emergency Buffers</div>
                    <div class="kpi-value">{icu_available} Ready</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Bed Occupancy Master Table
        st.markdown("<h3 class='section-spacing'>📋 Master Operational Ward Layout</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_beds.empty:
                st.dataframe(
                    df_beds,
                    use_container_width=True,
                    column_config={
                        "Bed ID": st.column_config.TextColumn("Asset ID Reference"),
                        "Ward": st.column_config.TextColumn("Facility Assignment"),
                        "Bed Type": st.column_config.TextColumn("Structural Tier Classification"),
                        "Patient Name": st.column_config.TextColumn("Occupying Demographics Profile"),
                        "Status": st.column_config.TextColumn("Allocation Pipeline State")
                    },
                    hide_index=True
                )
            else:
                st.info("Zero physical bed tracking matrices located inside clinical registries.")

        # 4. ICU Availability vs Recent Allocations Twin Columns Layout
        layout_left, layout_right = st.columns(2, gap="large")

        with layout_left:
            st.markdown("<h3 class='section-spacing'>⚡ ICU Emergency Readiness Matrix</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                if not df_icu_beds.empty:
                    for _, icu_bed in df_icu_beds.iterrows():
                        status_color = "#10B981" if icu_bed['Status'] == "Available" else "#EF4444"
                        st.markdown(f"""
                            <div class="icu-banner" style="border-left-color: {status_color};">
                                <div class="icu-header">
                                    <span>{icu_bed['Bed ID']} — {icu_bed['Bed Type']}</span>
                                    <span style="color: {status_color}; font-weight: 700; text-transform: uppercase;">{icu_bed['Status']}</span>
                                </div>
                                <div class="icu-text">
                                    Located at <b>{icu_bed['Ward']}</b>. Patient Target Mapping: <b>{icu_bed['Patient Name']}</b>. Continuous telemetry loops active.
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                else:
                    st.warning("No intensive care unit assets mapped within localization indexes.")
                    
                st.markdown("</div>", unsafe_allow_html=True)

        with layout_right:
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Infrastructure Allocation Streams</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 10px;'>", unsafe_allow_html=True)
                
                allocations = [
                    {"time": "18 Minutes Ago", "detail": "Bed BED-A101 successfully flipped to 'Occupied' for immediate patient profile Marcus Vance."},
                    {"time": "1 Hour Ago", "detail": "AI Predictive System optimized routing; triggered reservation sequence for BED-ICU1."},
                    {"time": "3 Hours Ago", "detail": "BED-ICU2 completed automated stabilization cycling loop and marked 'Available' for triage."},
                    {"time": "Yesterday", "detail": "Sanitization checkout finalized for unit frame profile BED-B202; patient John Doe assigned."}
                ]
                
                for activity in allocations:
                    st.markdown(f"""
                        <div class="activity-node">
                            <div class="activity-time">{activity['time']}</div>
                            <div class="activity-detail">{activity['detail']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as bed_management_runtime_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Administrative Bed Logistics Registry: {str(bed_management_runtime_error)}")

if __name__ == "__main__":
    main()