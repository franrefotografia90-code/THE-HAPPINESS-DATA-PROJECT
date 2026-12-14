"""Statistical modelling helpers used by the project and dashboard."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import pandas as pd
import statsmodels.api as sm
from scipy.stats import pearsonr
from sklearn.preprocessing import StandardScaler

TARGET: str = "Life evaluation (3-year average)"
PREDICTORS: tuple[str, ...] = (
    "Explained by: Log GDP per capita",
    "Explained by: Social support",
    "Explained by: Healthy life expectancy",
    "Explained by: Freedom to make life choices",
    "Explained by: Generosity",
    "Explained by: Perceptions of corruption",
)


@dataclass
class RegressionResult:
    """Container for a fitted OLS model and its analysis frame."""
    model: object
    analysis_data: pd.DataFrame
    standardized_coefficients: pd.Series


def correlation_table(data: pd.DataFrame, target: str = TARGET,
                      predictors: Sequence[str] = PREDICTORS) -> pd.DataFrame:
    """Compute pairwise Pearson correlations and p-values using complete pairs."""
    required = [target, *predictors]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    rows = []
    for predictor in predictors:
        pair = data[[target, predictor]].apply(pd.to_numeric, errors="coerce").dropna()
        if len(pair) < 3 or pair[target].nunique() < 2 or pair[predictor].nunique() < 2:
            r, p = float("nan"), float("nan")
        else:
            r, p = pearsonr(pair[target], pair[predictor])
        rows.append({"factor": predictor, "n": len(pair), "pearson_r": r, "p_value": p})
    return pd.DataFrame(rows)


def country_mean_correlation_table(
    data: pd.DataFrame,
    target: str = TARGET,
    predictors: Sequence[str] = PREDICTORS,
    country_col: str = "Country name",
    start_year: int = 2019,
    end_year: int = 2025,
) -> pd.DataFrame:
    """Describe cross-country Pearson correlations using one mean per country.

    Each factor uses pairwise-complete country means, so N may differ by factor.
    P-values are intentionally omitted: this table is an exploratory descriptive
    view, not a country-clustered inferential model.
    """
    if start_year > end_year:
        raise ValueError("start_year must be less than or equal to end_year")
    required = [country_col, "Year", target, *predictors]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    frame = data[required].copy()
    frame["Year"] = pd.to_numeric(frame["Year"], errors="coerce")
    frame = frame.loc[frame["Year"].between(start_year, end_year)]
    frame = frame.dropna(subset=[country_col])
    numeric = [target, *predictors]
    for column in numeric:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")

    means = frame.groupby(country_col, as_index=False)[numeric].mean()
    rows = []
    for predictor in predictors:
        pair = means[[target, predictor]].dropna()
        if len(pair) < 3 or pair[target].nunique() < 2 or pair[predictor].nunique() < 2:
            r = float("nan")
        else:
            r = float(pair[target].corr(pair[predictor], method="pearson"))
        rows.append({
            "factor": predictor,
            "n_countries": len(pair),
            "pearson_r": r,
        })
    return pd.DataFrame(rows)


def fit_country_mean_ols(data: pd.DataFrame, target: str = TARGET,
                         predictors: Sequence[str] = PREDICTORS,
                         country_col: str = "Country name",
                         year_col: str = "Year", start_year: int = 2019,
                         end_year: int = 2025) -> RegressionResult:
    """Fit HC3 OLS on country means after requiring complete yearly coverage.

    Years are normalized before filtering. Duplicate country-year records in
    the requested period are rejected rather than silently overweighted.
    Countries are retained only when all requested years are represented and
    all model variables are present for those years.
    """
    if start_year > end_year:
        raise ValueError("start_year must be less than or equal to end_year")

    required = [country_col, year_col, target, *predictors]
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    frame = data[required].copy()
    frame[year_col] = pd.to_numeric(frame[year_col], errors="coerce")
    frame = frame.loc[frame[year_col].between(start_year, end_year)].copy()
    frame = frame.dropna(subset=[country_col, year_col])

    duplicate_mask = frame.duplicated(subset=[country_col, year_col], keep=False)
    if duplicate_mask.any():
        examples = (
            frame.loc[duplicate_mask, [country_col, year_col]]
            .drop_duplicates()
            .head(5)
            .to_dict("records")
        )
        raise ValueError(
            "Duplicate country-year records found in the modelling period; "
            f"resolve them explicitly before fitting. Examples: {examples}"
        )

    frame = frame.dropna(subset=[target, *predictors])
    expected_years = set(range(start_year, end_year + 1))
    counts = frame.groupby(country_col)[year_col].agg(lambda values: set(values.astype(int)))
    eligible = counts[counts.map(lambda years: expected_years.issubset(years))].index
    frame = frame[frame[country_col].isin(eligible)]
    country_means = frame.groupby(country_col, as_index=False)[[target, *predictors]].mean()

    if country_means.empty or len(country_means) <= len(predictors) + 1:
        raise ValueError("Not enough complete countries to fit the regression model")

    x = sm.add_constant(country_means[list(predictors)], has_constant="add")
    model = sm.OLS(country_means[target], x).fit(cov_type="HC3")
    scaler_x = StandardScaler()
    scaler_y = StandardScaler()
    x_scaled = scaler_x.fit_transform(country_means[list(predictors)])
    y_scaled = scaler_y.fit_transform(country_means[[target]]).ravel()
    standardized = sm.OLS(y_scaled, sm.add_constant(x_scaled)).fit().params[1:]
    standardized_coefficients = pd.Series(
        standardized, index=list(predictors), name="standardized_beta"
    )
    return RegressionResult(
        model=model,
        analysis_data=country_means,
        standardized_coefficients=standardized_coefficients,
    )
