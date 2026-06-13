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
    
    /* Critical Resources Indicator Banners */
    .critical-banner {
        background: rgba(239, 68, 68, 0.03);
        border: 1px solid rgba(239, 68, 68, 0.2);
        border-left: 4px solid #EF4444;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 12px;
    }
    .critical-header {
        display: flex;
        justify-content: space-between;
        font-weight: 600;
        color: #FCA5A5;
        font-size: 0.95rem;
        margin-bottom: 4px;
    }
    .critical-text {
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
def load_resource_management_data():
    """Generates synthetic stock registries modeling real-time logistics telemetry vectors."""
    inventory_records = {
        "Resource ID": ["RES-4410", "RES-4411", "RES-4412", "RES-4413", "RES-4414", "RES-4415"],
        "Resource Name": ["Mechanical Ventilators", "PPE Protective Kits", "N95 Respirators", "ICU Cardiac Monitors", "Defibrillators", "Rapid Diagnostic Strips"],
        "Category": ["Critical Equipment", "Medical Supplies", "Medical Supplies", "Critical Equipment", "Critical Equipment", "Laboratory Lab"],
        "Quantity": [45, 1200, 2500, 30, 15, 800],
        "Available Quantity": [8, 950, 150, 4, 11, 620],
        "Status": ["Sufficient", "Sufficient", "Critical Low", "Critical Low", "Sufficient", "Sufficient"]
    }
    return pd.DataFrame(inventory_records)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage administrative structural frame
        df_resources = load_resource_management_data()
        
        # Sub-isolate structural critical items frames dynamically
        df_critical_filter = df_resources[df_resources["Status"] == "Critical Low"]
        
        # Compute specific item aggregate totals derived from matrix metrics
        total_items = df_resources["Quantity"].sum()
        total_available = df_resources["Available Quantity"].sum()
        total_utilized = total_items - total_available
        critical_count = len(df_critical_filter)

        # 1. Page Title Header
        st.title("⚡ Enterprise Resource Management")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Audit logistical inventory reserves, balance real-time device allocation cycles, and address supply-chain critical items alerts</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Metrics Row
        st.markdown("<h3 class='section-spacing'>📊 Inventory Asset Allocation Telemetry</h3>", unsafe_allow_html=True)
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Total Tracked Inventory</div>
                    <div class="kpi-value">{total_items:,} Units</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Available Clean Stock</div>
                    <div class="kpi-value">{total_available:,} Vacant</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Utilized Assets In-Use</div>
                    <div class="kpi-value">{total_utilized:,} Engaged</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #EF4444;">
                    <div class="kpi-title">Critical Shortage Vectors</div>
                    <div class="kpi-value">{critical_count} Shortages</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Resource Inventory Master Table
        st.markdown("<h3 class='section-spacing'>📋 Master Operational Supply Inventory</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_resources.empty:
                st.dataframe(
                    df_resources,
                    use_container_width=True,
                    column_config={
                        "Resource ID": st.column_config.TextColumn("Asset Ref ID"),
                        "Resource Name": st.column_config.TextColumn("Item Classification Name"),
                        "Category": st.column_config.TextColumn("Logistical Class Group"),
                        "Quantity": st.column_config.NumberColumn("Global Stock baseline", format="%d Units"),
                        "Available Quantity": st.column_config.NumberColumn("Ready-to-Deploy", format="%d Units"),
                        "Status": st.column_config.TextColumn("Replenishment Pipeline State")
                    },
                    hide_index=True
                )
            else:
                st.info("Zero active logistics tracking items found inside infrastructure records.")

        # 4. Critical Shortages vs Recent Allocation Activity Streams
        layout_left, layout_right = st.columns(2, gap="large")

        with layout_left:
            st.markdown("<h3 class='section-spacing'>🚨 Inventory Shortage Mitigation Alerts</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                
                if not df_critical_filter.empty:
                    for _, resource in df_critical_filter.iterrows():
                        pct_remaining = (resource['Available Quantity'] / resource['Quantity']) * 100
                        st.markdown(f"""
                            <div class="critical-banner">
                                <div class="critical-header">
                                    <span>{resource['Resource Name']} ({resource['Resource ID']})</span>
                                    <span style="font-weight: 700;">{pct_remaining:.1f}% Available</span>
                                </div>
                                <div class="critical-text">
                                    Classified under <b>{resource['Category']}</b>. Current localized available stock counts dropped to <b>{resource['Available Quantity']} out of {resource['Quantity']}</b>. Urgent procurements lifecycle required.
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                else:
                    st.success("✅ Logistical stock arrays fully balanced. Zero deficit warnings active.")
                    
                st.markdown("</div>", unsafe_allow_html=True)

        with layout_right:
            st.markdown("<h3 class='section-spacing'>⏱️ Recent Infrastructure Stock Dispatch Activity</h3>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 10px;'>", unsafe_allow_html=True)
                
                activities = [
                    {"time": "14 Minutes Ago", "detail": "Dispatched 2 units of Mechanical Ventilators (RES-4410) out to Emergency Ward Triage Floor 2."},
                    {"time": "45 Minutes Ago", "detail": "Procurement shipment registry initialized for N95 Respirators (RES-4412) to address active deficit warnings."},
                    {"time": "2 Hours Ago", "detail": "Automated system baseline balance verify checked out successfully for Rapid Diagnostic Strips."},
                    {"time": "Yesterday", "detail": "Batch inventory cycle load completed across Central Pharmaceutical Supply node hubs."}
                ]
                
                for asset_activity in activities:
                    st.markdown(f"""
                        <div class="activity-node">
                            <div class="activity-time">{asset_activity['time']}</div>
                            <div class="activity-detail">{asset_activity['detail']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as resource_management_runtime_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Administrative Logistics Supply Registry: {str(resource_management_runtime_error)}")

if __name__ == "__main__":
    main()