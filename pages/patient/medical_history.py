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
def load_medical_history_data():
    """Generates synthetic, structured data frames for health data modules."""
    # Treatment History Dataset
    treatments = {
        "Treatment ID": ["TX-9082", "TX-8411", "TX-7102"],
        "Disease": ["Essential Hypertension", "Acute Allergic Rhinitis", "Acute Bronchitis"],
        "Treatment Date": ["May 14, 2025", "Oct 12, 2025", "Jan 30, 2026"],
        "Doctor Name": ["Dr. Helen Aris", "Dr. Sarah Jenkins", "Dr. Marcus Vance"],
        "Status": ["Maintenance", "Concluded", "Concluded"]
    }
    
    # Diagnostic Reports Dataset
    reports = {
        "Report ID": ["REP-5541", "REP-4892", "REP-3104"],
        "Test Type": ["Lipid Profile Panel", "Comprehensive Metabolic Panel", "Electrocardiogram (ECG)"],
        "Date": ["Apr 10, 2026", "Jan 15, 2026", "Sep 22, 2025"],
        "Result": ["Optimal (LDL 95 mg/dL)", "Normal Range Baseline", "Normal Sinus Rhythm"]
    }
    
    # Vaccination History Dataset
    vaccinations = {
        "Vaccine ID": ["VAC-022", "VAC-109", "VAC-754"],
        "Vaccine Name": ["Influenza Seasonal", "COVID-19 Booster (mRNA)", "Tdap Booster"],
        "Date Administered": ["Oct 24, 2025", "May 11, 2025", "Aug 14, 2022"],
        "Facility": ["City General Health", "Metro Wellness Hub", "Northside Clinic"],
        "Next Due Date": ["Oct 2026", "As Advised", "Aug 2032"]
    }
    
    return pd.DataFrame(treatments), pd.DataFrame(reports), pd.DataFrame(vaccinations)


# ==========================================
# MAIN APPLICATION RUNTIME
# ==========================================
def main():
    try:
        # Fetch operational static database vectors
        df_treatments, df_reports, df_vaccinations = load_medical_history_data()

        # 1. Page Title Header
        st.title("📜 Medical History")
        st.markdown("<p style='color: #94A3B8; margin-top: -15px;'>Comprehensive repository of historic clinical data treatments, diagnostics, and prophylaxis records</p>", unsafe_allow_html=True)
        st.write("---")

        # 2. Medical Summary Section (KPI Row)
        st.markdown("<h3 class='section-spacing'>📊 Medical Baseline Summary</h3>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        
        with kpi_col1:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #38BDF8;">
                    <div class="kpi-title">Previous Treatments</div>
                    <div class="kpi-value">{len(df_treatments)} Logged</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col2:
            st.markdown(f"""
                <div class="kpi-container" style="border-left-color: #A78BFA;">
                    <div class="kpi-title">Diagnostic Reports</div>
                    <div class="kpi-value">{len(df_reports)} Available</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col3:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #F43F5E;">
                    <div class="kpi-title">Active Allergies</div>
                    <div class="kpi-value">2 Alerts</div>
                </div>
            """, unsafe_allow_html=True)
            
        with kpi_col4:
            st.markdown("""
                <div class="kpi-container" style="border-left-color: #E2E8F0;">
                    <div class="kpi-title">Chronic Conditions</div>
                    <div class="kpi-value">1 Diagnosed</div>
                </div>
            """, unsafe_allow_html=True)

        # 3. Treatment History Section
        st.markdown("<h3 class='section-spacing'>🩺 Historical Clinical Diagnoses & Treatments</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_treatments.empty:
                st.dataframe(
                    df_treatments,
                    use_container_width=True,
                    column_config={
                        "Treatment ID": st.column_config.TextColumn("ID Reference"),
                        "Disease": st.column_config.TextColumn("Condition / Illness"),
                        "Treatment Date": st.column_config.TextColumn("Onset / Session Date"),
                        "Doctor Name": st.column_config.TextColumn("Attending Physician"),
                        "Status": st.column_config.TextColumn("Clinical Outcome Status")
                    },
                    hide_index=True
                )
            else:
                st.info("No recorded historical treatments available in this ledger profile.")

        # 4. Diagnostic Reports Section
        st.markdown("<h3 class='section-spacing'>🔬 Laboratory & Diagnostic Test Reports</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_reports.empty:
                st.dataframe(
                    df_reports,
                    use_container_width=True,
                    column_config={
                        "Report ID": st.column_config.TextColumn("Report Code"),
                        "Test Type": st.column_config.TextColumn("Diagnostic Procedure Type"),
                        "Date": st.column_config.TextColumn("Evaluation Date"),
                        "Result": st.column_config.TextColumn("Report Findings Baseline")
                    },
                    hide_index=True
                )
            else:
                st.info("No validated laboratory reports located in file indices.")

        # 5. Vaccination History Section
        st.markdown("<h3 class='section-spacing'>💉 Prophylaxis & Immunization Records</h3>", unsafe_allow_html=True)
        with st.container():
            if not df_vaccinations.empty:
                st.dataframe(
                    df_vaccinations,
                    use_container_width=True,
                    column_config={
                        "Vaccine ID": st.column_config.TextColumn("Lot ID"),
                        "Vaccine Name": st.column_config.TextColumn("Immunization Target"),
                        "Date Administered": st.column_config.TextColumn("Administration Date"),
                        "Facility": st.column_config.TextColumn("Certified Dispensing Center"),
                        "Next Due Date": st.column_config.TextColumn("Projected Booster Date")
                    },
                    hide_index=True
                )
            else:
                st.info("No localized immunizations tracks found on the global network profile.")

    except Exception as history_exception:
        st.error(f"⚠️ App Engine Interruption encountered while parsing Ledger Architecture: {str(history_exception)}")

if __name__ == "__main__":
    main()