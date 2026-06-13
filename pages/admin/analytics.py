import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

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
    
    /* Analytical Observation Text Nodes */
    .observation-node {
        background: rgba(30, 41, 59, 0.3);
        border: 1px solid #1E293B;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
    }
    .observation-title {
        font-weight: 600;
        color: #38BDF8;
        font-size: 0.92rem;
        margin-bottom: 4px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .observation-text {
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
def load_analytics_datasets():
    """Generates synthetic statistical matrices for operational healthcare audits."""
    
    # 1. Disease Distribution Data Frame
    disease_data = {
        "Disease": ["Cardiovascular Risk", "Type II Diabetes", "Respiratory Distress", "Chronic Kidney Disease", "General Medicine"],
        "Patient Count": [420, 310, 245, 130, 179]
    }
    
    # 2. Patient Inflow Trend Analysis (Monthly)
    monthly_trends = {
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Admissions": [1120, 1250, 1190, 1340, 1410, 1284]
    }
    
    # 3. Departmental Resource Utilization
    resource_util = {
        "Department": ["Emergency", "ICU", "Cardiology", "General Ward", "Outpatient"],
        "Utilization Rate (%)": [92.4, 88.1, 84.6, 79.3, 65.2]
    }
    
    return pd.DataFrame(disease_data), pd.DataFrame(monthly_trends), pd.DataFrame(resource_util)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load localized dataframes containing analytical vectors
        df_disease, df_trends, df_resources = load_analytics_datasets()
        
        # 1. Page Title Header
        st.title("📊 Enterprise Operational Analytics")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Review macroeconomic clinical distributions, resource allocation efficiency parameters, and historical patient census streams</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Summary Section KPI Cards
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Total Active Patients</div>
                    <div class="kpi-value">1,284 Census</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Aggregated Recovery Rate</div>
                    <div class="kpi-value">92.4% Optimal</div>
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
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Resource Utilization Rate</div>
                    <div class="kpi-value">81.9% Balanced</div>
                </div>
            """, unsafe_allow_html=True)

        # Shared Plotly Layout Settings Base Configuration
        plotly_layout_defaults = dict(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=30, b=20),
            height=300,
            xaxis=dict(showgrid=False, tickfont=dict(color='#94A3B8'), linecolor='#1E293B'),
            yaxis=dict(showgrid=True, gridcolor='#1E293B', tickfont=dict(color='#94A3B8'), linecolor='#1E293B')
        )

        # 3. Row 1 Visualization Layout (Disease Pie Chart vs Patient Trend Line Chart)
        st.markdown("<h3 class='section-spacing'>📈 Inflow Demographics & Macro Trends</h3>", unsafe_allow_html=True)
        row1_col1, row1_col2 = st.columns(2, gap="large")

        with row1_col1:
            st.markdown("#### 🍩 Pathological Case Distribution Matrix")
            with st.container():
                fig_pie = px.pie(
                    df_disease, 
                    values='Patient Count', 
                    names='Disease',
                    color_discrete_sequence=['#06B6D4', '#38BDF8', '#A78BFA', '#10B981', '#F59E0B']
                )
                fig_pie.update_layout(**plotly_layout_defaults)
                fig_pie.update_layout(legend=dict(font=dict(color="#94A3B8"), orientation="v", yanchor="middle", y=0.5))
                fig_pie.update_traces(
    textposition='inside',
    textinfo='percent',
    hole=0.4
)
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                st.plotly_chart(fig_pie, use_container_width=True, config={'displayModeBar': False})
                st.markdown("</div>", unsafe_allow_html=True)

        with row1_col2:
            st.markdown("#### 📉 Historical Monthly Patient Admission Curve")
            with st.container():
                fig_line = go.Figure()
                fig_line.add_trace(go.Scatter(
                    x=df_trends["Month"], 
                    y=df_trends["Admissions"], 
                    mode='lines+markers',
                    line=dict(color='#38BDF8', width=3, shape='spline'),
                    marker=dict(size=8, color='#06B6D4'),
                    hoverinfo='x+y'
                ))
                fig_line.update_layout(**plotly_layout_defaults)
                
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                st.plotly_chart(fig_line, use_container_width=True, config={'displayModeBar': False})
                st.markdown("</div>", unsafe_allow_html=True)

        # 4. Row 2 Visualization Layout (Resource Utilization Bar Chart vs Analytical Insights Text)
        st.markdown("<h3 class='section-spacing'>⚡ Resource Optimization Index & Synthesis</h3>", unsafe_allow_html=True)
        row2_col1, row2_col2 = st.columns(2, gap="large")

        with row2_col1:
            st.markdown("#### 📊 Departmental Infrastructure Efficiency Matrix")
            with st.container():
                fig_bar = go.Figure()
                fig_bar.add_trace(go.Bar(
                    x=df_resources["Department"], 
                    y=df_resources["Utilization Rate (%)"],
                    marker_color='#10B981',
                    marker_line=dict(color='#06B6D4', width=1),
                    hoverinfo='y'
                ))
                fig_bar.update_layout(**plotly_layout_defaults)
                fig_bar.update_layout(yaxis=dict(range=[0, 100]))
                
                st.markdown("<div class='dashboard-card'>", unsafe_allow_html=True)
                st.plotly_chart(fig_bar, use_container_width=True, config={'displayModeBar': False})
                st.markdown("</div>", unsafe_allow_html=True)

        with row2_col2:
            st.markdown("#### 💡 Clinical Insights & Analytical Observations")
            with st.container():
                st.markdown("<div class='dashboard-card' style='height: 300px; overflow-y: auto;'>", unsafe_allow_html=True)
                
                insights_list = [
                    {
                        "icon": "⚠️",
                        "title": "Emergency Surge Allocation Priority",
                        "text": "The Emergency Department utilization tracking has saturated into a peak envelope at 92.4%. Real-time capacity routing systems advise balancing unassigned general ward beds to absorb ongoing admissions spikes."
                    },
                    {
                        "icon": "📈",
                        "title": "Cardiovascular Demographic Prevalence",
                        "text": "Cardiovascular conditions represent the leading baseline segment, capturing the largest slice of the clinical index. Medical supply chains should calibrate inventory lines to support continuous cardiac monitor deployments."
                    },
                    {
                        "icon": "✅",
                        "title": "Systemic Bed Stability Vector",
                        "text": "The composite recovery metric remains stabilized at an optimal 92.4% rate, correlating positively with recent AI-driven discharge optimization loops."
                    }
                ]
                
                for element in insights_list:
                    st.markdown(f"""
                        <div class="observation-node">
                            <div class="observation-title">
                                <span>{element['icon']}</span>
                                <span>{element['title']}</span>
                            </div>
                            <div class="observation-text">{element['text']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown("</div>", unsafe_allow_html=True)

    except Exception as operational_analytics_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Administrative Analytics System Framework: {str(operational_analytics_exception)}")

if __name__ == "__main__":
    main()