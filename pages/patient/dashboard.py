import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, timedelta
import random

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
    
    /* Global Sidebar overrides */
    section[data-testid="stSidebar"] {
        background-color: #0F172A;
        border-right: 1px solid #1E293B;
    }
    
    /* Standardized Custom Container Cards */
    .dashboard-card {
        background: linear-gradient(145deg, #131B2E 0%, #0F1524 100%);
        border: 1px solid #1E293B;
        border-radius: 14px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.4);
    }
    
    /* KPI Metric Cards Configuration */
    .kpi-container {
        background: linear-gradient(135deg, #111827 0%, #0B132B 100%);
        border: 1px solid #1E293B;
        border-left: 5px solid #06B6D4; /* Default Cyan Highlight */
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .kpi-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 20px -3px rgba(6, 182, 212, 0.15);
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
    .kpi-subtitle {
        color: #38BDF8;
        font-size: 0.78rem;
        margin-top: 4px;
        font-weight: 500;
    }
    
    /* Interactive Quick Access Menu Items */
    .quick-access-card {
        background: #141D30;
        border: 1px solid #22314D;
        border-radius: 12px;
        padding: 22px;
        text-align: center;
        height: 100%;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
    }
    .quick-access-card:hover {
        background: #1E2942;
        border-color: #06B6D4;
        transform: translateY(-4px);
        box-shadow: 0 10px 20px -5px rgba(6, 182, 212, 0.3);
    }
    .quick-icon {
        font-size: 2.2rem;
        margin-bottom: 12px;
    }
    .quick-title {
        color: #F8FAFC;
        font-size: 1.05rem;
        font-weight: 600;
        margin-bottom: 6px;
    }
    .quick-desc {
        color: #94A3B8;
        font-size: 0.82rem;
        line-height: 1.4;
    }
    
    /* Typography Overrides */
    h1, h2, h3, h4 {
        color: #F1F5F9 !important;
        font-weight: 600 !important;
        letter-spacing: -0.02em !important;
    }
    
    /* Custom spacing utils */
    .section-spacing {
        margin-top: 35px;
        margin-bottom: 15px;
    }
    
    /* Pandas/Streamlit Dataframe Custom wrapper overrides */
    div[data-testid="stDataFrame"] {
        background-color: #0F1524;
        border: 1px solid #1E293B;
        border-radius: 10px;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# SIMULATED APPLICATION DATA ENGINE
# ==========================================
def generate_health_metrics_data():
    """Generates synthetic timeline metrics for biometric visualization charts."""
    dates = [(datetime.now() - timedelta(days=x)).strftime("%b %d") for x in range(14, -1, -1)]
    
    # Blood pressure variations (Systolic / Diastolic)
    systolic = [122, 121, 125, 120, 119, 123, 121, 126, 122, 118, 120, 122, 124, 121, 119]
    diastolic = [80, 79, 82, 80, 78, 81, 80, 83, 81, 77, 79, 80, 81, 79, 78]
    
    # Heart rate trends
    heart_rate = [72, 75, 71, 68, 74, 78, 73, 70, 72, 76, 74, 69, 71, 73, 70]
    
    return pd.DataFrame({
        "Date": dates,
        "Systolic": systolic,
        "Diastolic": diastolic,
        "Heart Rate (BPM)": heart_rate
    })

def get_recent_activities():
    """Returns structured modern logs of patient healthcare occurrences."""
    return pd.DataFrame([
        {"Timestamp": "Today, 09:30 AM", "Activity/Event": "AI Risk Assessment Completed", "Category": "Analytics System", "Status": "Completed"},
        {"Timestamp": "Yesterday, 02:15 PM", "Activity/Event": "Prescription Renewed (Lisinopril)", "Category": "Pharmacy", "Status": "Active"},
        {"Timestamp": "Oct 24, 2026", "Activity/Event": "Lab Results Uploaded (Lipid Panel)", "Category": "Diagnostics", "Status": "Reviewed"},
        {"Timestamp": "Oct 20, 2026", "Activity/Event": "Cardiology Telehealth Consultation", "Category": "Appointment", "Status": "Concluded"}
    ])


# ==========================================
# MAIN DASHBOARD RUNTIME INTERFACES
# ==========================================
def main():
    try:
        # Load datasets securely
        df_metrics = generate_health_metrics_data()
        df_activity = get_recent_activities()

        # ------------------------------------------
        # HEADER & WELCOME APP BANNER
        # ------------------------------------------
        st.title("🏥 Patient Dashboard")
        
        current_hour = datetime.now().hour
        if current_hour < 12:
            greeting = "Good Morning"
        elif current_hour < 18:
            greeting = "Good Afternoon"
        else:
            greeting = "Good Evening"
            
        st.markdown(f"""
            <div class="dashboard-card" style="margin-top: 10px;">
                <h3 style='margin: 0; font-size: 1.45rem;'>{greeting}, Alexander Mercer</h3>
                <p style='color: #94A3B8; margin: 6px 0 0 0; font-size: 0.92rem;'>
                    Welcome to your personal healthcare command center. Your unified prediction models and real-time biometrics are processed and protected by localized medical enterprise AI.
                </p>
            </div>
        """, unsafe_allow_html=True)

        # ------------------------------------------
        # STRATEGIC KPI METRIC CARDS (ROW 1)
        # ------------------------------------------
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Upcoming Appointments</div>
                    <div class="kpi-value">1 Active</div>
                    <div class="kpi-subtitle">Dr. Aris (Cardio) - Nov 04</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Active Prescriptions</div>
                    <div class="kpi-value">3 Courses</div>
                    <div class="kpi-subtitle">Next Refill Automatic (Nov 12)</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #F43F5E;">
                    <div class="kpi-title">Disease Risk Score</div>
                    <div class="kpi-value">12.4%</div>
                    <div class="kpi-subtitle">📉 -1.2% Lower than regional baselines</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #10B981;">
                    <div class="kpi-title">Recovery Probability</div>
                    <div class="kpi-value">94.8%</div>
                    <div class="kpi-subtitle">▲ Highly optimal physiological trend</div>
                </div>
            """, unsafe_allow_html=True)

        # ------------------------------------------
        # HEALTH OVERVIEW SECTION (ROW 2 - CHARTS)
        # ------------------------------------------
        st.markdown("<h3 class='section-spacing'>📈 AI Vital Sign Telemetry Analytics</h3>", unsafe_allow_html=True)
        
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            # Multi-line plot tracking Blood Pressure parameters
            fig_bp = go.Figure()
            fig_bp.add_trace(go.Scatter(
                x=df_metrics["Date"], y=df_metrics["Systolic"],
                mode='lines+markers', name='Systolic (mmHg)',
                line=dict(color='#06B6D4', width=3),
                marker=dict(size=6)
            ))
            fig_bp.add_trace(go.Scatter(
                x=df_metrics["Date"], y=df_metrics["Diastolic"],
                mode='lines+markers', name='Diastolic (mmHg)',
                line=dict(color='#38BDF8', width=2, dash='dash'),
                marker=dict(size=5)
            ))
            fig_bp.update_layout(
                title=dict(text="Blood Pressure Performance Baseline", font=dict(color="#F1F5F9", size=14)),
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(l=15, r=15, t=45, b=15),
                xaxis=dict(showgrid=True, gridcolor="#1E293B"),
                yaxis=dict(showgrid=True, gridcolor="#1E293B", range=[60, 140])
            )
            st.components.v1.html(f"""
                <div style="background: linear-gradient(145deg, #131B2E 0%, #0F1524 100%); border: 1px solid #1E293B; border-radius: 14px; padding: 15px;">
                    {fig_bp.to_html(include_plotlyjs='cdn', full_html=False)}
                </div>
            """, height=380)

        with chart_col2:
            # Cardiovascular tracking trendlines
            fig_hr = go.Figure()
            fig_hr.add_trace(go.Scatter(
                x=df_metrics["Date"], y=df_metrics["Heart Rate (BPM)"],
                mode='lines+markers', name='Heart Rate',
                line=dict(color='#A78BFA', width=3),
                marker=dict(size=7, color='#C084FC')
            ))
            fig_hr.update_layout(
                title=dict(text="Resting Heart Rate Continuous Track (BPM)", font=dict(color="#F1F5F9", size=14)),
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(l=15, r=15, t=45, b=15),
                xaxis=dict(showgrid=True, gridcolor="#1E293B"),
                yaxis=dict(showgrid=True, gridcolor="#1E293B", range=[55, 90])
            )
            st.components.v1.html(f"""
                <div style="background: linear-gradient(145deg, #131B2E 0%, #0F1524 100%); border: 1px solid #1E293B; border-radius: 14px; padding: 15px;">
                    {fig_hr.to_html(include_plotlyjs='cdn', full_html=False)}
                </div>
            """, height=380)

        # ------------------------------------------
        # QUICK ACCESS ANALYTICS SECTIONS (ROW 3)
        # ------------------------------------------
        st.markdown("<h3 class='section-spacing'>⚡ Interactive AI Diagnostics Quick Access</h3>", unsafe_allow_html=True)
        
        qa_col1, qa_col2, qa_col3, qa_col4 = st.columns(4)
        
        with qa_col1:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">🧬</div>
                    <div class="quick-title">Disease Prediction</div>
                    <div class="quick-desc">Evaluate personal medical telemetry datasets against predictive engine structures.</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col2:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">🧪</div>
                    <div class="quick-title">Treatment Recommendation</div>
                    <div class="quick-desc">Review automated alternative dynamic variations customized to your phenotype data.</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col3:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">🔮</div>
                    <div class="quick-title">Outcome Prediction</div>
                    <div class="quick-desc">Project chronic risk vectors forward up to 36 months via predictive neural frameworks.</div>
                </div>
            """, unsafe_allow_html=True)
            
        with qa_col4:
            st.markdown("""
                <div class="quick-access-card">
                    <div class="quick-icon">🔔</div>
                    <div class="quick-title">Notifications</div>
                    <div class="quick-desc">Access real-time clinical laboratory dispatches and upcoming system scheduling markers.</div>
                </div>
            """, unsafe_allow_html=True)

        # ------------------------------------------
        # RECENT ACTIVITY SECTION (ROW 4)
        # ------------------------------------------
        st.markdown("<h3 class='section-spacing'>📋 Audit Trail & Recent Health Events</h3>", unsafe_allow_html=True)
        
        with st.container():
            st.dataframe(
                df_activity,
                use_container_width=True,
                column_config={
                    "Timestamp": st.column_config.TextColumn("Date & Time Summary"),
                    "Activity/Event": st.column_config.TextColumn("Descriptive Diagnostic Occurrence"),
                    "Category": st.column_config.TextColumn("Functional Classification Domain"),
                    "Status": st.column_config.TextColumn("System Process Verification")
                },
                hide_index=True
            )

    except Exception as dashboard_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Dashboard Framework: {str(dashboard_exception)}")

if __name__ == "__main__":
    main()