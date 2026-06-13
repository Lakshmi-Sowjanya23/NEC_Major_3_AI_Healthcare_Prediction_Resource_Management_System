import streamlit as st

# ──────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG  (must be the very first Streamlit call)
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Healthcare System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────────
# AUTHENTICATION  — entire auth logic lives in signin_signup.py
# ──────────────────────────────────────────────────────────────────────────────
from signin_signup import authentication_page, logout

authentication_page()           # renders login/signup UI; returns if already logged in

# If not authenticated, stop here — the auth page is already rendered above.
if not st.session_state.get("logged_in"):
    st.stop()

# ──────────────────────────────────────────────────────────────────────────────
# PAGE IMPORTS — Patient
# ──────────────────────────────────────────────────────────────────────────────
try:
    from pages.patient.dashboard import main as patient_dashboard
except Exception as _e:
    def patient_dashboard(): st.error(f"Could not load Patient Dashboard: {_e}")

try:
    from pages.patient.profile import main as patient_profile
except Exception as _e:
    def patient_profile(): st.error(f"Could not load Patient Profile: {_e}")

try:
    from pages.patient.appointments import main as patient_appointments
except Exception as _e:
    def patient_appointments(): st.error(f"Could not load Patient Appointments: {_e}")

try:
    from pages.patient.medical_history import main as patient_medical_history
except Exception as _e:
    def patient_medical_history(): st.error(f"Could not load Medical History: {_e}")

try:
    from pages.patient.prescriptions import main as patient_prescriptions
except Exception as _e:
    def patient_prescriptions(): st.error(f"Could not load Patient Prescriptions: {_e}")

try:
    from pages.patient.disease_prediction import main as patient_disease_prediction
except Exception as _e:
    def patient_disease_prediction(): st.error(f"Could not load Disease Prediction: {_e}")

try:
    from pages.patient.treatment_recommendation import main as patient_treatment_recommendation
except Exception as _e:
    def patient_treatment_recommendation(): st.error(f"Could not load Treatment Recommendation: {_e}")

try:
    from pages.patient.outcome_prediction import main as patient_outcome_prediction
except Exception as _e:
    def patient_outcome_prediction(): st.error(f"Could not load Outcome Prediction: {_e}")

try:
    from pages.patient.notifications import main as patient_notifications
except Exception as _e:
    def patient_notifications(): st.error(f"Could not load Notifications: {_e}")

# ──────────────────────────────────────────────────────────────────────────────
# PAGE IMPORTS — Doctor
# ──────────────────────────────────────────────────────────────────────────────
try:
    from pages.doctor.dashboard import main as doctor_dashboard
except Exception as _e:
    def doctor_dashboard(): st.error(f"Could not load Doctor Dashboard: {_e}")

try:
    from pages.doctor.appointments import main as doctor_appointments
except Exception as _e:
    def doctor_appointments(): st.error(f"Could not load Doctor Appointments: {_e}")

try:
    from pages.doctor.patients import main as doctor_patients
except Exception as _e:
    def doctor_patients(): st.error(f"Could not load Patients page: {_e}")

try:
    from pages.doctor.reports import main as doctor_reports
except Exception as _e:
    def doctor_reports(): st.error(f"Could not load Doctor Reports: {_e}")

try:
    from pages.doctor.prescriptions import main as doctor_prescriptions
except Exception as _e:
    def doctor_prescriptions(): st.error(f"Could not load Doctor Prescriptions: {_e}")

try:
    from pages.doctor.treatment_recommendation import main as doctor_treatment_recommendation
except Exception as _e:
    def doctor_treatment_recommendation(): st.error(f"Could not load Treatment Recommendation: {_e}")

try:
    from pages.doctor.outcome_prediction import main as doctor_outcome_prediction
except Exception as _e:
    def doctor_outcome_prediction(): st.error(f"Could not load Outcome Prediction: {_e}")

# ──────────────────────────────────────────────────────────────────────────────
# PAGE IMPORTS — Admin
# ──────────────────────────────────────────────────────────────────────────────
try:
    from pages.admin.dashboard import main as admin_dashboard
except Exception as _e:
    def admin_dashboard(): st.error(f"Could not load Admin Dashboard: {_e}")

try:
    from pages.admin.patient_management import main as admin_patient_management
except Exception as _e:
    def admin_patient_management(): st.error(f"Could not load Patient Management: {_e}")

try:
    from pages.admin.doctor_management import main as admin_doctor_management
except Exception as _e:
    def admin_doctor_management(): st.error(f"Could not load Doctor Management: {_e}")

try:
    from pages.admin.appointment_management import main as admin_appointment_management
except Exception as _e:
    def admin_appointment_management(): st.error(f"Could not load Appointment Management: {_e}")

try:
    from pages.admin.bed_management import main as admin_bed_management
except Exception as _e:
    def admin_bed_management(): st.error(f"Could not load Bed Management: {_e}")

try:
    from pages.admin.resource_management import main as admin_resource_management
except Exception as _e:
    def admin_resource_management(): st.error(f"Could not load Resource Management: {_e}")

try:
    from pages.admin.forecasting import main as admin_forecasting
except Exception as _e:
    def admin_forecasting(): st.error(f"Could not load Forecasting: {_e}")

try:
    from pages.admin.analytics import main as admin_analytics
except Exception as _e:
    def admin_analytics(): st.error(f"Could not load Analytics: {_e}")

try:
    from pages.admin.reports import main as admin_reports
except Exception as _e:
    def admin_reports(): st.error(f"Could not load Admin Reports: {_e}")

# ──────────────────────────────────────────────────────────────────────────────
# NAVIGATION CONFIG
# ──────────────────────────────────────────────────────────────────────────────

PATIENT_PAGES = {
    "📊 Dashboard":                  patient_dashboard,
    "👤 Profile":                    patient_profile,
    "📅 Appointments":               patient_appointments,
    "📋 Medical History":            patient_medical_history,
    "💊 Prescriptions":              patient_prescriptions,
    "🔬 Disease Prediction":         patient_disease_prediction,
    "💡 Treatment Recommendation":   patient_treatment_recommendation,
    "📈 Outcome Prediction":         patient_outcome_prediction,
    "🔔 Notifications":              patient_notifications,
}

DOCTOR_PAGES = {
    "📊 Dashboard":                  doctor_dashboard,
    "📅 Appointments":               doctor_appointments,
    "🧑‍⚕️ Patients":                  doctor_patients,
    "📄 Reports":                    doctor_reports,
    "💊 Prescriptions":              doctor_prescriptions,
    "💡 Treatment Recommendation":   doctor_treatment_recommendation,
    "📈 Outcome Prediction":         doctor_outcome_prediction,
}

ADMIN_PAGES = {
    "📊 Dashboard":                  admin_dashboard,
    "🧑‍⚕️ Patient Management":        admin_patient_management,
    "👨‍⚕️ Doctor Management":          admin_doctor_management,
    "📅 Appointment Management":     admin_appointment_management,
    "🛏️ Bed Management":             admin_bed_management,
    "🏗️ Resource Management":        admin_resource_management,
    "📉 Forecasting":                admin_forecasting,
    "📊 Analytics":                  admin_analytics,
    "📄 Reports":                    admin_reports,
}

ROLE_PAGES = {
    "Patient": PATIENT_PAGES,
    "Doctor":  DOCTOR_PAGES,
    "Admin":   ADMIN_PAGES,
}

ROLE_ICONS = {"Patient": "🧑‍🦯", "Doctor": "👨‍⚕️", "Admin": "🛡️"}

# ──────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────────────────────────────────

def _show_sidebar() -> None:
    role  = st.session_state.role
    user  = st.session_state.user or {}
    pages = ROLE_PAGES.get(role, {})

    with st.sidebar:
        st.markdown(
            "<h2 style='margin-bottom:0;'>🏥 AI Healthcare</h2>"
            "<p style='color:grey; margin-top:0; font-size:0.82rem;'>"
            "Prediction &amp; Resource Management</p>",
            unsafe_allow_html=True,
        )
        st.divider()

        st.markdown(
            f"**{ROLE_ICONS.get(role, '')} {role}**  \n"
            f"<span style='color:grey; font-size:0.82rem;'>"
            f"{user.get('full_name', '')} · {user.get('username', '')}"
            f"</span>",
            unsafe_allow_html=True,
        )
        st.divider()

        st.markdown("**Navigation**")
        current = st.session_state.get("current_page", "")

        for page_name in pages:
            is_active = current == page_name
            if st.button(
                page_name,
                key=f"nav_{page_name}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            ):
                st.session_state.current_page = page_name
                st.rerun()

        st.divider()
        if st.button("🚪 Logout", use_container_width=True):
            logout()

# ──────────────────────────────────────────────────────────────────────────────
# MAIN APP (post-login)
# ──────────────────────────────────────────────────────────────────────────────

role  = st.session_state.role
pages = ROLE_PAGES.get(role, {})

# Ensure current_page is initialised and valid
if "current_page" not in st.session_state or st.session_state.current_page not in pages:
    st.session_state.current_page = list(pages.keys())[0] if pages else ""

_show_sidebar()

current  = st.session_state.current_page
page_fn  = pages.get(current)

if page_fn:
    try:
        page_fn()
    except Exception as e:
        st.error(f"Error loading '{current}': {e}")
        st.info("Select another page from the sidebar or contact support.")
else:
    st.warning("No pages available for this role.")