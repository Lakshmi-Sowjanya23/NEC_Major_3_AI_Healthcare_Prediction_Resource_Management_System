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
    
    /* Quick Access Action Cards */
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
        font-size: 0.95rem;
        font-weight: 600;
    }
    
    /* Activity Feed Styles */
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
def load_dashboard_data():
    """Generates synthetic analytics data for the clinical overview panels."""
    # Active Patient Pool Records
    patient_data = {
        "Patient ID": ["PT-8842", "PT-8843", "PT-8844", "PT-8845"],
        "Name": ["Alexander Mercer", "Elena Rostova", "Marcus Vance", "Sarah Jenkins"],
        "Age / Gen": ["34 / M", "29 / F", "52 / M", "41 / F"],
        "Condition": ["Essential Hypertension", "Type II Diabetes", "Cardiovascular Risk", "Stable Baseline"],
        "Risk Index": [61.5, 49.2, 74.2, 11.4],
        "Triage State": ["Stable", "Observation", "High Risk", "Cleared"]
    }
    
    # Chart Series for Patient Stream Volume Trends
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    admissions = [42, 55, 48, 70, 64, 85]
    discharges = [38, 45, 50, 58, 60, 78]
    
    return pd.DataFrame(patient_data), months, admissions, discharges


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Load local storage arrays
        df_patients, months, admissions, discharges = load_dashboard_data()

        # 1. Welcome Section & Title Header
        st.title("🩺 Doctor Dashboard")
        current_hour = datetime.now().hour
        greeting = "Good Morning" if current_hour < 12 else "Good Afternoon" if current_hour < 18 else "Good Evening"
        st.markdown(f"<p style='color: #94A3B8; margin-top: -15px;'>{greeting}, Dr. Helen Aris | Clinical Command Center Baseline</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. KPI Metrics Cards Section
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #06B6D4;">
                    <div class="kpi-title">Today's Appointments</div>
                    <div class="kpi-value">12 Scheduled</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Active Patients</div>
                    <div class="kpi-value">148 Under Care</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #F59E0B;">
                    <div class="kpi-title">Pending Reports</div>
                    <div class="kpi-value">5 Actionable</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Treatment Success Rate</div>
                    <div class="kpi-value">94.8% AI Target</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Patient Overview & Analytics Section
        st.markdown("<h3 class='section-spacing'>📊 Patient Analytics & Admission Trends</h3>", unsafe_allow_html=True)
        
        graph_col, list_col = st.columns([3, 2], gap="large")
        
        with graph_col:
            with st.container():
                # Plotly Trace Mapping for Patient Volume Metrics
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=months, y=admissions, name="Admissions", line=dict(color='#06B6D4', width=3), mode='lines+markers'))
                fig.add_trace(go.Scatter(x=months, y=discharges, name="Discharges", line=dict(color='#10B981', width=3, dash='dash'), mode='lines+markers'))
                
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    margin=dict(l=20, r=20, t=10, b=20),
                    height=280,
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color="#94A3B8")),
                    xaxis=dict(showgrid=True, gridcolor='#1E293B', tickfont=dict(color='#94A3B8')),
                    yaxis=dict(showgrid=True, gridcolor='#1E293B', tickfont=dict(color='#94A3B8'))
                )
                
                
                st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
                
                
            # Active Triage Data Table List
            st.markdown("<h4 style='margin-bottom: 10px;'>📋 Managed Care Patient Registry Focus</h4>", unsafe_allow_html=True)
            st.dataframe(
                df_patients,
                use_container_width=True,
                column_config={
                    "Risk Index": st.column_config.ProgressColumn("Neural Risk Index", min_value=0, max_value=100, format="%.1f%%"),
                    "Triage State": st.column_config.TextColumn("Classification State")
                },
                hide_index=True
            )

        with list_col:
            # Recent Activity Section
            st.markdown("<h4 style='margin-top: 0;'>⏱️ Recent Live Activity Feed</h4>", unsafe_allow_html=True)
            with st.container():
                st.markdown("<div class='dashboard-card' style='padding-bottom: 5px;'>", unsafe_allow_html=True)
                
                activities = [
                    {"time": "10 Mins Ago", "text": "AI inferred outcome prediction score for Patient PT-8842 updated to Stable."},
                    {"time": "45 Mins Ago", "text": "New prescription array dispatched to local pharmacy for Patient PT-8844."},
                    {"time": "2 Hours Ago", "text": "Lab verification upload completed for Patient PT-8843 [Lipid Profile Panel]."},
                    {"time": "4 Hours Ago", "text": "Urgent triage override flagged for Patient PT-8844 (Cardio Vector Alert)."},
                    {"time": "Yesterday", "text": "Discharge checklist finalized and logged for Patient baseline tracker profile PT-8845."}
                ]
                
                for act in activities:
                    st.markdown(f"""
                        <div class="activity-item">
                            <div class="activity-time">{act['time']}</div>
                            <div class="activity-text">{act['text']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                

        # 4. Quick Access Interface Matrices
        st.markdown("<h3 class='section-spacing'>⚡ Core Engine Quick Access Modules</h3>", unsafe_allow_html=True)
        
        qa_col1, qa_col2, qa_col3, qa_col4, qa_col5, qa_col6 = st.columns(6)
        
        with qa_col1:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">👥</div>
                    <div class="quick-title">Patients</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col2:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">📅</div>
                    <div class="quick-title">Appointments</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col3:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">📋</div>
                    <div class="quick-title">Reports</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col4:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">💊</div>
                    <div class="quick-title">Prescriptions</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col5:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">🧪</div>
                    <div class="quick-title">Recommendations</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col6:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">🔮</div>
                    <div class="quick-title">Predictions</div>
                </div>
            """, unsafe_allow_html=True)

    except Exception as dashboard_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Dashboard Framework: {str(dashboard_exception)}")

if __name__ == "__main__":
    main()