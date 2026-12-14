import numpy as np
import pandas as pd
import pytest

from src.data import clean_dataset
from src.modeling import (
    PREDICTORS,
    TARGET,
    correlation_table,
    country_mean_correlation_table,
    fit_country_mean_ols,
)


def test_clean_dataset_preserves_rows_and_trims_country_names():
    source = pd.DataFrame({" Country name ": [" Finland ", " Denmark "], "Year": [2025, 2024]})
    cleaned = clean_dataset(source)
    assert len(cleaned) == 2
    assert cleaned.loc[0, "Country name"] == "Finland"
    assert str(cleaned["Year"].dtype) == "Int64"


def test_clean_dataset_rejects_non_dataframe():
    with pytest.raises(TypeError):
        clean_dataset([1, 2, 3])


def test_correlation_table_returns_pairwise_sample_size():
    frame = pd.DataFrame({TARGET: [1, 2, 3, 4],
                          PREDICTORS[1]: [2, 4, 6, None]})
    result = correlation_table(frame, predictors=[PREDICTORS[1]])
    assert result.loc[0, "n"] == 3
    assert result.loc[0, "pearson_r"] == pytest.approx(1.0)


def test_country_mean_correlations_use_one_row_per_country():
    rows = []
    for index, country in enumerate(["A", "B", "C", "D"]):
        for year in range(2019, 2022):
            rows.append({
                "Country name": country,
                "Year": year,
                TARGET: index + year / 1000,
                PREDICTORS[1]: index * 2 + year / 1000,
            })
    result = country_mean_correlation_table(
        pd.DataFrame(rows), predictors=[PREDICTORS[1]],
        start_year=2019, end_year=2021,
    )
    assert result.loc[0, "n_countries"] == 4
    assert result.loc[0, "pearson_r"] == pytest.approx(1.0)
    assert "p_value" not in result.columns


def test_country_mean_correlations_handle_constant_columns():
    frame = pd.DataFrame({
        "Country name": ["A", "B", "C"],
        "Year": [2025, 2025, 2025],
        TARGET: [3, 3, 3],
        PREDICTORS[1]: [1, 2, 3],
    })
    result = country_mean_correlation_table(frame, predictors=[PREDICTORS[1]])
    assert np.isnan(result.loc[0, "pearson_r"])


def make_regression_frame(n_countries=12):
    rng = np.random.default_rng(2026)
    rows = []
    for country_index in range(n_countries):
        country_effects = rng.normal(size=len(PREDICTORS))
        for year in range(2019, 2026):
            values = country_effects + rng.normal(scale=0.15, size=len(PREDICTORS))
            row = {
                "Country name": f"Country {country_index:02d}",
                "Year": str(year),
            }
            row.update(dict(zip(PREDICTORS, values)))
            row[TARGET] = (
                2.0
                + 0.8 * values[0]
                + 1.1 * values[1]
                - 0.4 * values[2]
                + 0.6 * values[3]
                + 0.2 * values[4]
                - 0.3 * values[5]
            )
            rows.append(row)
    return pd.DataFrame(rows)


def test_country_mean_regression_normalizes_string_years_and_uses_hc3():
    frame = make_regression_frame()
    result = fit_country_mean_ols(frame)

    assert len(result.analysis_data) == 12
    assert result.model.nobs == 12
    assert result.model.cov_type == "HC3"
    assert result.standardized_coefficients.notna().all()


def test_country_mean_regression_excludes_incomplete_country():
    frame = make_regression_frame()
    frame = frame.drop(frame[(frame["Country name"] == "Country 00") &
                             (frame["Year"] == "2022")].index)

    result = fit_country_mean_ols(frame)

    assert len(result.analysis_data) == 11
    assert "Country 00" not in set(result.analysis_data["Country name"])


def test_country_mean_regression_rejects_duplicate_country_year():
    frame = make_regression_frame()
    duplicate = frame.iloc[[0]].copy()
    frame = pd.concat([frame, duplicate], ignore_index=True)

    with pytest.raises(ValueError, match="Duplicate country-year"):
        fit_country_mean_ols(frame)


def test_country_mean_regression_rejects_missing_columns():
    with pytest.raises(ValueError, match="Missing required columns"):
        fit_country_mean_ols(pd.DataFrame({"Country name": ["A"], "Year": [2025]}))
