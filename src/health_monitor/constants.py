from pathlib import Path

# Project directories, all made from repo root so nothing is hardcoded.

ROOT_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

REQUIRED_COLS = [
    "WTKG3",
    "HTM4",
    "_BMI5",
    "_TOTINDA",
    "_SMOKER3",
    "_RACEGR3",
    "_SEX",
    "_FRUTSU1",
    "_VEGESU1",
    "_DRNKWK3",
    "_AGE80",
    "MENTHLTH",
    "PHYSHLTH",
    "SLEPTIM1",
    "ECIGNOW3",
    "_HLTHPL2",
    "MEDCOST1",
    "_EDUCAG",
    "INCOME3",
    "CHECKUP1",
    "PERSDOC3",
    "_URBSTAT",
    "QSTLANG",
    "DIABETE4",
    "DIABAGE4",
    "DIABTYPE",
    "INSULIN1",
    "PREGNANT",
    "_LLCPWT",
    "_STSTR",
    "_PSU",
    "_STATE",
]

CATEGORICAL_COLS = [
    "_TOTINDA",
    "_SMOKER3",
    "_RACEGR3",
    "_SEX",
    "ECIGNOW3",
    "_HLTHPL2",
    "MEDCOST1",
    "_EDUCAG",
    "INCOME3",
    "CHECKUP1",
    "PERSDOC3",
    "_URBSTAT",
    "QSTLANG",
    "DIABETE4",
    "DIABTYPE",
    "INSULIN1",
    "PREGNANT",
]

CATEGORICAL_COLS_RENAMED = [
    "physical_activity_past_30d",
    "smoker_status",
    "race_ethnicity",
    "sex",
    "ecig_use",
    "has_health_insurance",
    "could_not_afford_doctor",
    "education_level",
    "income_level",
    "time_since_last_checkup",
    "has_personal_doctor",
    "urban_rural",
    "survey_language",
    "diabetes_ever_told",
    "diabetes_type",
    "taking_insulin",
]
