"""Application-wide configuration constants."""

from pathlib import Path


# Project metadata
PROJECT_TITLE = "AI-Powered Healthcare Prediction & Resource Management System"
PAGE_TITLE = PROJECT_TITLE
PAGE_ICON = "\U0001F3E5"

# Dark theme colors
BACKGROUND_COLOR = "#0E1117"
SECONDARY_BACKGROUND_COLOR = "#1A1D24"
PRIMARY_ACCENT_COLOR = "#00B4D8"
SECONDARY_ACCENT_COLOR = "#2EC4B6"
SUCCESS_COLOR = "#4CAF50"
WARNING_COLOR = "#FF9800"
ERROR_COLOR = "#F44336"
TEXT_COLOR = "#FFFFFF"
SECONDARY_TEXT_COLOR = "#B0BEC5"

# Project directories
BASE_DIR = Path(__file__).resolve().parent
DATASETS_DIR = BASE_DIR / "datasets"
DATABASE_DIR = BASE_DIR / "database"
MODELS_DIR = BASE_DIR / "models"
EXPORTS_DIR = BASE_DIR / "exports"
CSV_EXPORTS_DIR = EXPORTS_DIR / "csv"
PDF_EXPORTS_DIR = EXPORTS_DIR / "pdf"
EXCEL_EXPORTS_DIR = EXPORTS_DIR / "excel"

# Database file
DATABASE_PATH = DATABASE_DIR / "healthcare.db"

# Machine learning model files
DISEASE_PREDICTION_MODEL_PATH = MODELS_DIR / "disease_prediction_model.pkl"
OUTCOME_PREDICTION_MODEL_PATH = MODELS_DIR / "outcome_prediction_model.pkl"
BED_FORECASTING_MODEL_PATH = MODELS_DIR / "bed_forecasting_model.pkl"
RESOURCE_FORECASTING_MODEL_PATH = MODELS_DIR / "resource_forecasting_model.pkl"

# Date and time display formats
DATE_FORMAT = "%Y-%m-%d"
TIME_FORMAT = "%H:%M:%S"
