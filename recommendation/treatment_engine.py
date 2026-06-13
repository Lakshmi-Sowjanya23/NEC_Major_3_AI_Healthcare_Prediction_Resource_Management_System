"""
recommendation/treatment_engine.py

Treatment recommendation engine for the AI-Powered Healthcare Prediction &
Resource Management System.

Provides purely educational, rule-based guidance — specialist routing,
suggested diagnostic tests, and general lifestyle advice — for a curated set
of common diseases.  This module does **not** perform clinical diagnosis,
prescribe medications, or substitute for professional medical advice.
"""

import logging

# ---------------------------------------------------------------------------
# Module-level logger
# ---------------------------------------------------------------------------
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Knowledge base
# ---------------------------------------------------------------------------

# Maps normalised disease name → recommended specialist
_SPECIALIST_MAP: dict[str, str] = {
    "diabetes": "Endocrinologist",
    "heart disease": "Cardiologist",
    "kidney disease": "Nephrologist",
    "cancer": "Oncologist",
    "hypertension": "Cardiologist",
    "asthma": "Pulmonologist",
    "stroke": "Neurologist",
    "alzheimer's disease": "Neurologist",
    "arthritis": "Rheumatologist",
    "osteoporosis": "Orthopedic Specialist",
    "anemia": "Hematologist",
    "thyroid disease": "Endocrinologist",
    "liver disease": "Hepatologist",
    "pneumonia": "Pulmonologist",
    "tuberculosis": "Pulmonologist",
    "hiv/aids": "Infectious Disease Specialist",
    "depression": "Psychiatrist",
    "anxiety disorder": "Psychiatrist",
    "obesity": "Bariatric Specialist",
    "parkinson's disease": "Neurologist",
}

# Maps normalised disease name → list of suggested diagnostic tests
_TESTS_MAP: dict[str, list[str]] = {
    "diabetes": [
        "Fasting Blood Glucose",
        "HbA1c (Glycated Haemoglobin)",
        "Oral Glucose Tolerance Test (OGTT)",
        "Urinalysis",
        "Lipid Profile",
    ],
    "heart disease": [
        "Electrocardiogram (ECG/EKG)",
        "Echocardiogram",
        "Stress Test (Treadmill Test)",
        "Coronary Angiography",
        "Lipid Profile",
        "Cardiac Enzymes (Troponin, CK-MB)",
    ],
    "kidney disease": [
        "Serum Creatinine",
        "Blood Urea Nitrogen (BUN)",
        "Glomerular Filtration Rate (eGFR)",
        "Urinalysis with Microscopy",
        "Urine Protein-to-Creatinine Ratio",
        "Kidney Ultrasound",
    ],
    "cancer": [
        "Complete Blood Count (CBC)",
        "Tumour Marker Panel",
        "CT Scan / MRI Imaging",
        "PET Scan",
        "Biopsy",
        "Genetic / Molecular Testing",
    ],
    "hypertension": [
        "Blood Pressure Monitoring (24-hour Ambulatory)",
        "Electrocardiogram (ECG)",
        "Renal Function Tests",
        "Lipid Profile",
        "Urinalysis",
        "Fundoscopy (Eye Examination)",
    ],
    "asthma": [
        "Spirometry (Pulmonary Function Test)",
        "Peak Expiratory Flow (PEF) Monitoring",
        "Chest X-Ray",
        "Allergy Skin-Prick Test",
        "Fractional Exhaled Nitric Oxide (FeNO)",
    ],
    "stroke": [
        "CT Scan of the Brain",
        "MRI Brain with Diffusion Weighting",
        "Carotid Ultrasound",
        "Electrocardiogram (ECG)",
        "Complete Blood Count (CBC)",
        "Coagulation Profile (PT/INR)",
    ],
    "alzheimer's disease": [
        "Cognitive Assessment (MMSE / MoCA)",
        "MRI Brain",
        "PET Scan (Amyloid / FDG)",
        "CSF Biomarkers (Amyloid-β, Tau)",
        "Neuropsychological Evaluation",
    ],
    "arthritis": [
        "Rheumatoid Factor (RF)",
        "Anti-CCP Antibodies",
        "Erythrocyte Sedimentation Rate (ESR)",
        "C-Reactive Protein (CRP)",
        "X-Ray of Affected Joints",
        "Synovial Fluid Analysis",
    ],
    "osteoporosis": [
        "DEXA Scan (Bone Mineral Density)",
        "Serum Calcium and Phosphorus",
        "Vitamin D Level",
        "Parathyroid Hormone (PTH)",
        "X-Ray Spine",
    ],
    "anemia": [
        "Complete Blood Count (CBC)",
        "Peripheral Blood Smear",
        "Serum Iron and Ferritin",
        "Total Iron Binding Capacity (TIBC)",
        "Vitamin B12 and Folate Levels",
        "Reticulocyte Count",
    ],
    "thyroid disease": [
        "Thyroid Stimulating Hormone (TSH)",
        "Free T3 and Free T4",
        "Thyroid Antibodies (Anti-TPO, Anti-TG)",
        "Thyroid Ultrasound",
        "Radioactive Iodine Uptake Scan",
    ],
    "liver disease": [
        "Liver Function Tests (LFTs)",
        "Hepatitis B and C Serology",
        "Abdominal Ultrasound",
        "Liver Biopsy",
        "Prothrombin Time (PT/INR)",
        "Alpha-Fetoprotein (AFP)",
    ],
    "pneumonia": [
        "Chest X-Ray",
        "Complete Blood Count (CBC)",
        "Sputum Culture and Sensitivity",
        "Blood Culture",
        "Pulse Oximetry",
        "CT Chest (if indicated)",
    ],
    "tuberculosis": [
        "Mantoux Tuberculin Skin Test (TST)",
        "Interferon-Gamma Release Assay (IGRA)",
        "Chest X-Ray",
        "Sputum AFB Smear and Culture",
        "GeneXpert MTB/RIF (Molecular Test)",
    ],
    "hiv/aids": [
        "HIV Antibody / Antigen Test (4th Generation)",
        "CD4 Count",
        "HIV Viral Load",
        "Complete Blood Count (CBC)",
        "Hepatitis B and C Co-infection Screen",
        "STI Screening Panel",
    ],
    "depression": [
        "PHQ-9 Depression Screening",
        "Thyroid Function Tests (to exclude thyroid cause)",
        "Complete Blood Count (CBC)",
        "Vitamin D and B12 Levels",
        "Psychological / Neuropsychological Evaluation",
    ],
    "anxiety disorder": [
        "GAD-7 Anxiety Screening",
        "Thyroid Function Tests",
        "Complete Blood Count (CBC)",
        "Echocardiogram (to exclude cardiac cause)",
        "Psychological Evaluation",
    ],
    "obesity": [
        "Body Mass Index (BMI) Calculation",
        "Waist Circumference Measurement",
        "Fasting Blood Glucose and HbA1c",
        "Lipid Profile",
        "Liver Function Tests (LFTs)",
        "Thyroid Function Tests",
    ],
    "parkinson's disease": [
        "Clinical Neurological Examination",
        "MRI Brain",
        "DaTscan (Dopamine Transporter Scan)",
        "Neuropsychological Assessment",
        "Autonomic Function Tests",
    ],
}

# Maps normalised disease name → general, educational lifestyle advice
_ADVICE_MAP: dict[str, str] = {
    "diabetes": (
        "Adopt a balanced, low-glycaemic diet rich in vegetables, whole grains, and lean "
        "proteins. Engage in at least 150 minutes of moderate physical activity per week. "
        "Monitor blood glucose levels regularly as advised by your healthcare provider. "
        "Maintain a healthy weight, stay well hydrated, and attend all scheduled follow-up "
        "appointments."
    ),
    "heart disease": (
        "Follow a heart-healthy diet low in saturated fats, trans fats, and sodium. "
        "Incorporate regular aerobic exercise such as walking or swimming. Avoid smoking "
        "and limit alcohol intake. Manage stress through relaxation techniques such as "
        "yoga or mindfulness. Attend regular cardiac check-ups and monitor blood pressure "
        "and cholesterol levels as directed."
    ),
    "kidney disease": (
        "Follow a kidney-friendly diet that limits sodium, potassium, and phosphorus "
        "as guided by a registered dietitian. Stay adequately hydrated but do not "
        "over-consume fluids without medical guidance. Avoid over-the-counter "
        "anti-inflammatory pain relievers unless approved by your doctor. Monitor blood "
        "pressure closely and attend nephrology appointments regularly."
    ),
    "cancer": (
        "Maintain a nutritious, well-balanced diet to support immune function. Engage "
        "in gentle physical activity as tolerated. Attend all oncology consultations and "
        "scheduled screening appointments. Seek emotional and psychological support through "
        "counselling or support groups. Avoid tobacco, limit alcohol, and protect skin "
        "from excessive sun exposure."
    ),
    "hypertension": (
        "Reduce sodium (salt) intake and follow a DASH-style diet rich in fruits, "
        "vegetables, and low-fat dairy. Exercise regularly — aim for at least 30 minutes "
        "of moderate activity on most days. Limit alcohol and caffeine consumption. "
        "Practise stress-management techniques. Monitor blood pressure at home and keep "
        "all scheduled medical appointments."
    ),
    "asthma": (
        "Identify and avoid personal triggers such as allergens, tobacco smoke, or "
        "air pollutants. Keep living spaces clean and well-ventilated. Follow your "
        "healthcare provider's action plan and carry your reliever inhaler at all times. "
        "Engage in regular, low-intensity exercise as tolerated. Report any worsening "
        "of symptoms promptly."
    ),
    "stroke": (
        "Adopt a heart-healthy diet, control blood pressure, and avoid smoking. "
        "Engage in supervised physical rehabilitation exercises as recommended. "
        "Attend speech, occupational, or physiotherapy sessions if prescribed. "
        "Monitor and manage underlying risk factors such as diabetes, hypertension, "
        "and high cholesterol. Maintain regular neurological follow-ups."
    ),
    "alzheimer's disease": (
        "Engage in regular mental stimulation activities such as reading, puzzles, and "
        "social interaction. Maintain a structured daily routine to reduce confusion. "
        "Ensure a safe home environment with appropriate adaptations. Encourage family "
        "involvement and caregiver support. Attend regular neurology and memory clinic "
        "follow-ups."
    ),
    "arthritis": (
        "Participate in low-impact exercises such as swimming or cycling to maintain "
        "joint mobility. Apply heat or cold therapy to manage pain and stiffness. "
        "Maintain a healthy weight to reduce stress on joints. Use ergonomic aids where "
        "necessary. Attend physiotherapy sessions and rheumatology follow-ups as advised."
    ),
    "osteoporosis": (
        "Ensure adequate dietary calcium through dairy products, leafy greens, and "
        "fortified foods. Obtain safe sun exposure or supplementation to maintain "
        "vitamin D levels as directed. Perform weight-bearing exercises such as walking "
        "or light resistance training. Avoid smoking and excessive alcohol. Implement "
        "fall-prevention measures at home."
    ),
    "anemia": (
        "Consume iron-rich foods such as leafy vegetables, legumes, and lean meats. "
        "Pair iron-rich foods with vitamin C sources to enhance absorption. Avoid tea "
        "or coffee immediately after meals as they can inhibit iron uptake. Rest "
        "adequately and avoid overexertion. Attend follow-up appointments to monitor "
        "blood counts."
    ),
    "thyroid disease": (
        "Follow a balanced diet; consult your healthcare provider about iodine intake "
        "relative to your specific thyroid condition. Take any prescribed thyroid "
        "management as consistently scheduled by your doctor. Monitor symptoms such as "
        "weight changes, fatigue, and mood shifts. Attend regular thyroid function "
        "testing as recommended."
    ),
    "liver disease": (
        "Abstain from alcohol entirely. Follow a low-fat, high-fibre diet and maintain "
        "a healthy weight. Avoid self-medicating with herbal supplements without medical "
        "approval, as some can be hepatotoxic. Stay up to date with hepatitis "
        "vaccinations where applicable. Attend hepatology follow-ups and imaging studies "
        "as scheduled."
    ),
    "pneumonia": (
        "Rest adequately and stay well hydrated. Complete the full course of any "
        "prescribed treatment even if symptoms improve early. Use breathing exercises "
        "as advised to help clear the lungs. Avoid smoking. Seek immediate medical "
        "attention if breathing difficulty worsens, or if you develop a high fever "
        "or chest pain."
    ),
    "tuberculosis": (
        "Complete the full prescribed treatment course without interruption to prevent "
        "drug resistance. Ensure good ventilation in living spaces. Maintain a nutritious "
        "diet to support immune recovery. Inform close contacts so they can be screened. "
        "Attend all follow-up sputum tests and appointments with the TB clinic."
    ),
    "hiv/aids": (
        "Adhere consistently to antiretroviral therapy (ART) as prescribed. Maintain "
        "a nutritious diet and engage in regular, moderate physical activity. Attend "
        "all CD4 count and viral load monitoring appointments. Practise safe behaviours "
        "to prevent onward transmission. Seek psychological and peer support services "
        "to promote mental wellbeing."
    ),
    "depression": (
        "Engage in regular physical activity, which is shown to improve mood. Maintain "
        "a consistent sleep routine and balanced diet. Stay socially connected with "
        "trusted friends or family. Consider structured talking therapies such as "
        "cognitive behavioural therapy (CBT) as recommended by your provider. "
        "Reach out to a mental health professional if symptoms persist or worsen."
    ),
    "anxiety disorder": (
        "Practise evidence-based relaxation techniques such as deep breathing, progressive "
        "muscle relaxation, or mindfulness meditation. Limit caffeine and alcohol intake. "
        "Maintain a regular sleep schedule and exercise routine. Consider structured "
        "psychotherapy such as CBT with a qualified therapist. Communicate openly with "
        "your healthcare provider about your symptoms."
    ),
    "obesity": (
        "Work with a healthcare team to set realistic, gradual weight-loss goals. "
        "Adopt a calorie-appropriate, nutrient-dense diet and reduce ultra-processed "
        "food consumption. Incorporate at least 150–300 minutes of moderate aerobic "
        "activity per week. Monitor progress through regular weigh-ins and medical "
        "check-ups. Seek behavioural support or counselling if emotional eating is "
        "a factor."
    ),
    "parkinson's disease": (
        "Engage in regular physiotherapy and targeted exercise programmes (e.g. "
        "balance training, tai chi) to maintain mobility. Occupational therapy can "
        "help adapt daily living activities. Maintain a high-fibre diet and adequate "
        "hydration to manage constipation. Attend neurology follow-ups consistently. "
        "Connect with Parkinson's disease support groups for emotional and practical "
        "support."
    ),
}

# Defaults used when the disease is not found in the knowledge base
_DEFAULT_SPECIALIST = "General Physician"
_DEFAULT_TESTS: list[str] = []
_DEFAULT_ADVICE = (
    "Consult a qualified healthcare professional for a thorough evaluation. "
    "Maintain a balanced diet, stay physically active, get adequate sleep, "
    "and avoid tobacco and excessive alcohol. Keep all scheduled medical "
    "appointments and report any new or worsening symptoms promptly."
)


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _normalise(disease: str) -> str:
    """Return a lowercase, whitespace-stripped version of *disease*.

    Parameters
    ----------
    disease : str
        Raw disease name supplied by the caller.

    Returns
    -------
    str
        Normalised string suitable for knowledge-base lookup.
    """
    return disease.strip().lower()


# ---------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------

def recommend_specialist(disease: str) -> str:
    """Return the most appropriate medical specialist for *disease*.

    Performs a case-insensitive lookup against an internal knowledge base.
    Falls back to ``"General Physician"`` for unrecognised or invalid inputs.

    Parameters
    ----------
    disease : str
        Name of the disease or condition (e.g. ``"Diabetes"``).

    Returns
    -------
    str
        Name of the recommended specialist (e.g. ``"Endocrinologist"``), or
        ``"General Physician"`` when the disease is unknown.

    Examples
    --------
    >>> recommend_specialist("Diabetes")
    'Endocrinologist'
    >>> recommend_specialist("Unknown Condition")
    'General Physician'
    """
    if not isinstance(disease, str) or not disease.strip():
        logger.warning(
            "recommend_specialist received an invalid input: %r. "
            "Returning default specialist.",
            disease,
        )
        return _DEFAULT_SPECIALIST

    try:
        key = _normalise(disease)
        specialist = _SPECIALIST_MAP.get(key, _DEFAULT_SPECIALIST)
        logger.debug("recommend_specialist('%s') → '%s'.", disease, specialist)
        return specialist
    except Exception as exc:  # noqa: BLE001
        logger.error("Unexpected error in recommend_specialist: %s", exc)
        return _DEFAULT_SPECIALIST


def recommend_tests(disease: str) -> list[str]:
    """Return a list of suggested diagnostic tests for *disease*.

    Parameters
    ----------
    disease : str
        Name of the disease or condition (e.g. ``"Heart Disease"``).

    Returns
    -------
    list[str]
        A list of suggested test names, or an empty list when the disease
        is unknown or the input is invalid.

    Examples
    --------
    >>> recommend_tests("Hypertension")
    ['Blood Pressure Monitoring (24-hour Ambulatory)', ...]
    >>> recommend_tests("Unknown Condition")
    []
    """
    if not isinstance(disease, str) or not disease.strip():
        logger.warning(
            "recommend_tests received an invalid input: %r. "
            "Returning empty test list.",
            disease,
        )
        return list(_DEFAULT_TESTS)

    try:
        key = _normalise(disease)
        tests = _TESTS_MAP.get(key, list(_DEFAULT_TESTS))
        # Return a copy so callers cannot mutate the internal knowledge base.
        result = list(tests)
        logger.debug("recommend_tests('%s') → %d test(s).", disease, len(result))
        return result
    except Exception as exc:  # noqa: BLE001
        logger.error("Unexpected error in recommend_tests: %s", exc)
        return list(_DEFAULT_TESTS)


def generate_treatment_plan(disease: str) -> dict:
    """Generate a general, educational treatment plan for *disease*.

    Combines specialist routing, diagnostic test suggestions, and lifestyle
    advice into a single structured dictionary.  All advice is educational
    only and must **not** be construed as clinical diagnosis or a
    prescription.

    Parameters
    ----------
    disease : str
        Name of the disease or condition (e.g. ``"Cancer"``).

    Returns
    -------
    dict
        A dictionary with the following keys:

        * ``"specialist"`` (:class:`str`) – Recommended medical specialist.
        * ``"recommended_tests"`` (:class:`list[str]`) – Suggested diagnostic
          tests.
        * ``"advice"`` (:class:`str`) – General educational lifestyle advice.

        Sensible defaults are returned for unknown or invalid diseases.

    Examples
    --------
    >>> plan = generate_treatment_plan("Kidney Disease")
    >>> plan["specialist"]
    'Nephrologist'
    >>> isinstance(plan["recommended_tests"], list)
    True
    >>> isinstance(plan["advice"], str)
    True
    """
    # Build a safe default plan used as a fallback.
    default_plan: dict = {
        "specialist": _DEFAULT_SPECIALIST,
        "recommended_tests": list(_DEFAULT_TESTS),
        "advice": _DEFAULT_ADVICE,
    }

    if not isinstance(disease, str) or not disease.strip():
        logger.warning(
            "generate_treatment_plan received an invalid input: %r. "
            "Returning default plan.",
            disease,
        )
        return default_plan

    try:
        key = _normalise(disease)

        specialist = _SPECIALIST_MAP.get(key, _DEFAULT_SPECIALIST)
        recommended_tests = list(_TESTS_MAP.get(key, _DEFAULT_TESTS))
        advice = _ADVICE_MAP.get(key, _DEFAULT_ADVICE)

        plan: dict = {
            "specialist": specialist,
            "recommended_tests": recommended_tests,
            "advice": advice,
        }

        logger.debug(
            "generate_treatment_plan('%s') → specialist='%s', tests=%d.",
            disease,
            specialist,
            len(recommended_tests),
        )
        return plan

    except Exception as exc:  # noqa: BLE001
        logger.error("Unexpected error in generate_treatment_plan: %s", exc)
        return default_plan