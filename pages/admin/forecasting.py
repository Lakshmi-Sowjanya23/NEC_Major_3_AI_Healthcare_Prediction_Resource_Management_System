import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta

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
    
    /* Insight Alert Box Styling */
    .insight-box {
        background: rgba(6, 182, 212, 0.02);
        border: 1px solid rgba(148, 163, 184, 0.12);
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }
    .insight-header {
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
def load_forecasting_data():
    """Generates synthetic multi-variant time-series parameters modeling a 7-day future prediction window."""
    base_date = datetime.now().date()
    date_range = [base_date + timedelta(days=x) for x in range(7)]
    
    # Structural demand and supply forecast models
    bed_forecast_data = {
        "Date": date_range,
        "Predicted ICU Beds": [28, 31, 34, 32, 29, 35, 38],
        "Predicted General Beds": [92, 98, 104, 101, 97, 106, 112],
        "Available Capacity Baseline": [130] * 7
    }
    
    resource_forecast_data = {
        "Date": date_range,
        "Ventilator Demand (Units)": [12, 14, 15, 13, 11, 16, 18],
        "PPE Bundles (x10)": [85, 90, 94, 88, 82, 97, 105],
        "N95 Resupply Index": [60, 62, 68, 65, 58, 70, 74]
    }
    
    return pd.DataFrame(bed_forecast_data), pd.DataFrame(resource_forecast_data)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load localized future timeline analytics sets
        df_beds, df_resources = load_forecasting_data()
        
        # Formulate core calculation indices for the summary indicators
        target_bed_demand = int(df_beds["Predicted ICU Beds"].iloc[-1] + df_beds["Predicted General Beds"].iloc[-1])
        target_patient_inflow = 42  # Synthetic daily aggregate target index
        resource_index = "Optimal"
        model_accuracy = "94.8%"

        # 1. Page Title Header
        st.title("🔮 Predictive Resource Forecasting")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Leverage deep neural time-series architectures to extrapolate capacity thresholds, patient influx vectors, and supply-chain depletion nodes</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Metrics Section
        st.markdown("<h3 class='section-spacing'>📊 7-Day Horizon AI Target Parameters</h3>", unsafe_allow_html=True)
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Predicted Bed Demand</div>
                    <div class="kpi-value">{target_bed_demand} Cores</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Expected Patient Inflow</div>
                    <div class="kpi-value">+{target_patient_inflow} Admissions</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Predicted Resource Status</div>
                    <div class="kpi-value">{resource_index} Supply</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Forecast Model Accuracy</div>
                    <div class="kpi-value">{model_accuracy} MAPE</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Dynamic Forecasting Line Chart Blocks Layout Split
        st.markdown("<h3 class='section-spacing'>📈 System Capacity Projections & Resource Trends</h3>", unsafe_allow_html=True)
        chart_col1, chart_col2 = st.columns(2, gap="large")

        # Common Plotly Chart Formatting Layout Configuration
        chart_theme_settings = dict(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=30, b=20),
            height=300,
            hovermode='x unified',
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color="#94A3B8")),
            xaxis=dict(showgrid=False, tickfont=dict(color='#94A3B8'), linecolor='#1E293B'),
            yaxis=dict(showgrid=True, gridcolor='#1E293B', tickfont=dict(color='#94A3B8'), linecolor='#1E293B')
        )

        with chart_col1:
            st.markdown("#### 🛏️ Bed Capacity & Occupancy Influx Model")
            with st.container():
                fig_beds = go.Figure()
                fig_beds.add_trace(go.Scatter(x=df_beds["Date"], y=df_beds["Predicted ICU Beds"], name="ICU Trend", line=dict(color='#06B6D4', width=3, shape='spline')))
                fig_beds.add_trace(go.Scatter(x=df_beds["Date"], y=df_beds["Predicted General Beds"], name="General Ward Trend", line=dict(color='#A78BFA', width=3, shape='spline')))
                fig_beds.add_trace(go.Scatter(x=df_beds["Date"], y=df_beds["Available Capacity Baseline"], name="Max Safe Threshold", line=dict(color='#EF4444', width=2, dash='dash')))
                
                fig_beds.update_layout(**chart_theme_settings)
                
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                st.plotly_chart(fig_beds, use_container_width=True, config={'displayModeBar': False})
                st.markdown("</div>", unsafe_allow_html=True)

        with chart_col2:
            st.markdown("#### ⚡ High-Value Equipment & Consumables Depletion Curve")
            with st.container():
                fig_res = go.Figure()
                fig_res.add_trace(go.Scatter(x=df_resources["Date"], y=df_resources["Ventilator Demand (Units)"], name="Ventilator Allocations", line=dict(color='#10B981', width=3, shape='spline')))
                fig_res.add_trace(go.Scatter(x=df_resources["Date"], y=df_resources["PPE Bundles (x10)"], name="PPE Consumables", line=dict(color='#F59E0B', width=2, shape='spline')))
                fig_res.add_trace(go.Scatter(x=df_resources["Date"], y=df_resources["N95 Resupply Index"], name="N95 Logistics Index", line=dict(color='#38BDF8', width=2, shape='spline')))
                
                fig_res.update_layout(**chart_theme_settings)
                
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                st.plotly_chart(fig_res, use_container_width=True, config={'displayModeBar': False})
                st.markdown("</div>", unsafe_allow_html=True)

        # 4. Forecast Summary & Insight Block
        st.markdown("<h3 class='section-spacing'>💡 AI Engine Synthesized Analytical Insights</h3>", unsafe_allow_html=True)
        with st.container():
            st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
            
            insights = [
                {
                    "icon": "🚨", 
                    "title": "Approaching Bed Capacity Threshold", 
                    "text": "An aggregate bed demand of 150 cores is predicted toward the 7th day cycle. General ward capacity thresholds will enter yellow caution envelopes. Cross-routing protocols recommended."
                },
                {
                    "icon": "📦", 
                    "title": "Consumables Depletion Acceleration", 
                    "text": "PPE and N95 logistics trends identify a +15% usage trajectory over the 72-hour window. Reorder execution layers should trigger within the next corporate accounting sync."
                },
                {
                    "icon": "🤖", 
                    "title": "Machine Learning Routing Context", 
                    "text": "Inferences derived using unweighted temporal transformer architectures operating on moving baseline parameters. Data updates and structural weight syncs complete dynamically every 24 operational hours."
                }
            ]
            
            for ins in insights:
                st.markdown(f"""
                    <div class="insight-box">
                        <div class="insight-header">
                            <span>{ins['icon']}</span>
                            <span>{ins['title']}</span>
                        </div>
                        <div class="insight-text">{ins['text']}</div>
                    </div>
                """, unsafe_allow_html=True)
                
            st.markdown("</div>", unsafe_allow_html=True)

    except Exception as forecasting_runtime_error:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Administrative Analytical Forecast Framework: {str(forecasting_runtime_error)}")

if __name__ == "__main__":
    main()