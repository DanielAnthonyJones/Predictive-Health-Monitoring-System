import numpy as np
import pandas as pd
import pytest

from health_monitor import constants
from health_monitor.cleaning import (
    clean_data,
    missing_report,
    save_report,
    validate_columns,
)
from health_monitor.schema import CLEAN_COLS, REQUIRED_COLS

# A single response, test will change the values needed.

default_response = {
    "WTKG3": 8000,
    "HTM4": 175,
    "_BMI5": 2612,
    "_TOTINDA": 1,
    "_SMOKER3": 4,
    "_RACEGR3": 1,
    "_SEX": 1,
    "_FRUTSU1": 100,
    "_VEGESU1": 150,
    "_DRNKWK3": 200,
    "_AGE80": 50,
    "_AGEG5YR": 7,
    "MENTHLTH": 88,  # 88 = none
    "PHYSHLTH": 88,
    "SLEPTIM1": 7,
    "ECIGNOW3": 1,
    "_HLTHPL2": 1,
    "MEDCOST1": 2,
    "_EDUCAG": 3,
    "INCOME3": 7,
    "CHECKUP1": 1,
    "PERSDOC3": 1,
    "_URBSTAT": 1,
    "QSTLANG": 1,
    "DIABETE4": 3,
    "DIABAGE4": np.nan,
    "DIABTYPE": np.nan,
    "INSULIN1": np.nan,
    "PREGNANT": np.nan,
    "_LLCPWT": 100,
    "_STSTR": 11011,
    "_PSU": 2025000001,
    "_STATE": 1,
}


def make_raw(rows: list[dict]) -> pd.DataFrame:
    """Build a raw BRFSS DataFrame: one row per dict, defaults for the rest.

    {**default_response, **row} merges the two dictionaries; where both have the
    same key, the value from `row` wins.
    """
    return pd.DataFrame([{**default_response, **row} for row in rows], dtype=float)


def clean_one(**overrides) -> pd.Series:
    """Clean a single raw row and return it as a Series."""
    clean_df, _ = clean_data(make_raw([overrides]))
    assert len(clean_df) == 1, "the test row was unexpectedly removed"
    return clean_df.iloc[0]


def test_defaults_cover_every_required_column():
    # If schema.REQUIRED_COLS changes, this fails first.
    assert set(default_response) == set(REQUIRED_COLS)


def test_default_row_is_kept():
    clean_df, _ = clean_data(make_raw([{}]))
    assert len(clean_df) == 1


# ---------------------------------------------------------------------------
# validate_columns
# ---------------------------------------------------------------------------


@pytest.fixture
def valid_df():
    test_df = {col: [1, 2] for col in REQUIRED_COLS}
    test_df["EXTRA_COL"] = [101, np.nan]
    return pd.DataFrame(test_df)


def test_returns_only_required_columns(valid_df):
    result = validate_columns(valid_df)
    assert list(result.columns) == REQUIRED_COLS


def test_drop_extra_columns(valid_df):
    result = validate_columns(valid_df)
    assert "EXTRA_COL" not in result.columns


def test_one_column_missing(valid_df):
    df = valid_df.drop(columns=["_BMI5"])
    with pytest.raises(ValueError, match="_BMI5"):
        validate_columns(df)


def test_list_every_missing_column(valid_df):
    df = valid_df.drop(columns=["_BMI5", "DIABETE4", "_LLCPWT"])
    with pytest.raises(ValueError) as error:
        validate_columns(df)
    message = str(error.value)
    for col in ["_BMI5", "DIABETE4", "_LLCPWT"]:
        assert col in message


def test_validate_does_not_change_input(valid_df):
    before = valid_df.copy()
    validate_columns(valid_df)
    pd.testing.assert_frame_equal(valid_df, before)


# ---------------------------------------------------------------------------
# Rescaling
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw_col", "raw_value", "clean_col", "expected"),
    [
        ("WTKG3", 8391, "weight_kg", 83.91),
        ("HTM4", 165, "height_m", 1.65),
        ("_FRUTSU1", 250, "fruit_per_day", 2.5),
        ("_VEGESU1", 157, "vegetables_per_day", 1.57),
        ("_DRNKWK3", 467, "alcohol_drinks_per_week", 4.67),
    ],
)
def test_implied_decimals_divided_by_100(raw_col, raw_value, clean_col, expected):
    row = clean_one(**{raw_col: raw_value})
    # pytest.approx: ""==" can fail because decmials are stored slightly imprecise
    assert row[clean_col] == pytest.approx(expected)


def test_small_value_becomes_zero():
    # pandas reads SAS zero as 5.397605e-79
    row = clean_one(_DRNKWK3=5.397605e-79)
    assert row["alcohol_drinks_per_week"] == 0


# ---------------------------------------------------------------------------
# BMI
# ---------------------------------------------------------------------------


def test_bmi_calculated_from_weight_and_height():
    # 80 kg / (2.0 m)^2 = 20.0
    row = clean_one(WTKG3=8000, HTM4=200, _BMI5=2000)
    assert row["bmi"] == pytest.approx(20.0)


def test_bmi_uses_own_calculation_not_cdc_value():
    # CDC value is wrong on purpose, the calculation should replace it
    row = clean_one(WTKG3=8000, HTM4=200, _BMI5=9999)
    assert row["bmi"] == pytest.approx(20.0)


def test_bmi_stays_missing():
    row = clean_one(WTKG3=2268, HTM4=239, _BMI5=np.nan)
    assert pd.isna(row["bmi"])


def test_bmi_missing_when_weight_missing():
    row = clean_one(WTKG3=np.nan)
    assert pd.isna(row["bmi"])


def test_bmi_missing_when_height_missing():
    row = clean_one(HTM4=np.nan)
    assert pd.isna(row["bmi"])


# ---------------------------------------------------------------------------
# Missing codes (don't know / refused / not asked) become NaN
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw_col", "code", "clean_col"),
    [
        ("_TOTINDA", 9, "physical_activity_past_30d"),
        ("_SMOKER3", 9, "smoker_status"),
        ("_RACEGR3", 9, "race_ethnicity"),
        ("_EDUCAG", 9, "education_level"),
        ("_HLTHPL2", 9, "has_health_insurance"),
        ("MENTHLTH", 77, "poor_mental_health_days"),
        ("MENTHLTH", 99, "poor_mental_health_days"),
        ("PHYSHLTH", 77, "poor_physical_health_days"),
        ("PHYSHLTH", 99, "poor_physical_health_days"),
        ("SLEPTIM1", 77, "sleep_hours"),
        ("SLEPTIM1", 99, "sleep_hours"),
        ("INCOME3", 77, "income_level"),
        ("INCOME3", 99, "income_level"),
        ("ECIGNOW3", 7, "ecig_use"),
        ("ECIGNOW3", 9, "ecig_use"),
        ("MEDCOST1", 7, "could_not_afford_doctor"),
        ("MEDCOST1", 9, "could_not_afford_doctor"),
        ("CHECKUP1", 7, "time_since_last_checkup"),
        ("CHECKUP1", 9, "time_since_last_checkup"),
        ("PERSDOC3", 7, "has_personal_doctor"),
        ("PERSDOC3", 9, "has_personal_doctor"),
        ("_DRNKWK3", 99900, "alcohol_drinks_per_week"),
    ],
)
def test_missing_codes_become_nan(raw_col, code, clean_col):
    row = clean_one(**{raw_col: code})
    assert pd.isna(row[clean_col])


# ---------------------------------------------------------------------------
# Recoding
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw_col", "clean_col"),
    [
        ("_SEX", "sex"),
        ("_TOTINDA", "physical_activity_past_30d"),
        ("_HLTHPL2", "has_health_insurance"),
        ("MEDCOST1", "could_not_afford_doctor"),
    ],
)
def test_yes_no_columns_recoded_to_0_and_1(raw_col, clean_col):
    assert clean_one(**{raw_col: 1})[clean_col] == 1
    assert clean_one(**{raw_col: 2})[clean_col] == 0


@pytest.mark.parametrize(("age_group", "expected"), [(14, 1), (1, 0), (7, 0), (13, 0)])
def test_age_imputed_flag(age_group, expected):
    row = clean_one(_AGEG5YR=age_group)
    assert row["age_imputed"] == expected


def test_age_imputed_only_contains_0_and_1():
    raw = make_raw([{"_AGEG5YR": g} for g in range(1, 15)])
    clean_df, _ = clean_data(raw)
    assert set(clean_df["age_imputed"]) <= {0, 1}


# ---------------------------------------------------------------------------
# Target
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(("code", "expected"), [(1, 1), (2, 0), (3, 0), (4, 0)])
def test_target_recoded(code, expected):
    row = clean_one(DIABETE4=code)
    assert row["diabetes_ever_told"] == expected


@pytest.mark.parametrize(
    ("overrides", "should_be_kept"),
    [
        # target
        ({"DIABETE4": 1}, True),  # has diabetes
        ({"DIABETE4": 3}, True),  # no diabetes
        ({"DIABETE4": 7}, False),  # don't know
        ({"DIABETE4": 9}, False),  # refused
        ({"DIABETE4": np.nan}, False),  # missing
        # pregnancy
        ({"PREGNANT": 1}, False),  # pregnant
        ({"PREGNANT": 2}, True),  # not pregnant
        ({"PREGNANT": np.nan}, True),  # not asked (men, older women)
        # type 1 rule
        ({"DIABETE4": 1, "DIABTYPE": 1, "INSULIN1": 1}, False),  # type 1 + insulin
        ({"DIABETE4": 1, "DIABTYPE": 1, "INSULIN1": 2}, True),  # type 1, no insulin
        ({"DIABETE4": 1, "DIABTYPE": 2, "INSULIN1": 1}, True),  # type 2 on insulin
        ({"DIABETE4": 1, "DIABTYPE": 7, "INSULIN1": 1}, True),  # unknown type
        ({"DIABETE4": 1, "DIABTYPE": np.nan}, True),  # not asked
    ],
)
def test_row_exclusions(overrides, should_be_kept):
    clean_df, _ = clean_data(make_raw([overrides]))
    assert (len(clean_df) == 1) == should_be_kept


# ---------------------------------------------------------------------------
# Output shape
# ---------------------------------------------------------------------------


def test_output_columns_match_schema():
    clean_df, _ = clean_data(make_raw([{}]))
    assert list(clean_df.columns) == CLEAN_COLS


# ---------------------------------------------------------------------------
# Reports
# ---------------------------------------------------------------------------


def test_missing_report_counts():
    df = pd.DataFrame({"a": [1, np.nan, np.nan, 4], "b": [1, 2, 3, np.nan]})
    report = missing_report(df)
    assert list(report["missing"]) == [2, 1]
    assert list(report["missing_pct"]) == [50.0, 25.0]


def test_save_report_writes_csv(tmp_path, monkeypatch):
    # temporary folder so the test never touches outputs/
    monkeypatch.setattr(constants, "REPORTS_DIR", tmp_path)
    report = pd.DataFrame({"step": ["Raw"], "rows": [10]})

    path = save_report(report, "test_report")

    assert path == tmp_path / "cleaning" / "test_report.csv"
    pd.testing.assert_frame_equal(pd.read_csv(path), report)
