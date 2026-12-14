"""Streamlit dashboard for the World Happiness Report 2026 worksheet."""
from pathlib import Path
import sys

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data import SHEET_NAME, clean_dataset, download_dataset, load_dataset
from src.modeling import PREDICTORS, TARGET, correlation_table

st.set_page_config(page_title="The Happiness Data Project", page_icon="🌍", layout="wide")
st.title("🌍 The Happiness Data Project")
st.caption("Six Seven Analytics · Keep calm and trust the data.")
st.markdown("Descriptive exploration of life evaluation and its six explanatory factors. Associations are not causal effects.")

@st.cache_data(show_spinner="Downloading / loading official dataset…")
def get_data() -> pd.DataFrame:
    path = download_dataset(ROOT / "data" / "raw" / "world_happiness_2026.xlsx")
    return clean_dataset(load_dataset(path, SHEET_NAME))

try:
    df = get_data()
except Exception as exc:  # show actionable information in the UI
    st.error(f"Could not load the official dataset: {exc}")
    st.stop()

if TARGET not in df.columns or "Year" not in df.columns or "Country name" not in df.columns:
    st.error("The downloaded worksheet does not have the expected World Happiness Report columns.")
    st.stop()

min_year, max_year = int(df["Year"].min()), int(df["Year"].max())
year_range = st.slider("Year range", min_value=min_year, max_value=max_year,
                       value=(max(2019, min_year), max_year))
subset = df[df["Year"].between(*year_range)].copy()

col1, col2, col3 = st.columns(3)
col1.metric("Countries", f"{subset['Country name'].nunique():,}")
col2.metric("Observations", f"{len(subset):,}")
col3.metric("Mean life evaluation", f"{subset[TARGET].mean():.3f}")

st.subheader("Life evaluation over time")
trend = subset.groupby("Year", as_index=False).agg(mean_life_evaluation=(TARGET, "mean"), countries=("Country name", "nunique"))
fig_trend = px.line(trend, x="Year", y="mean_life_evaluation", markers=True,
                    hover_data=["countries"], labels={"mean_life_evaluation": "Mean life evaluation", "Year": "Year"})
st.plotly_chart(fig_trend, width="stretch")

st.subheader("Country comparison")
countries = sorted(subset["Country name"].dropna().unique())
selected = st.multiselect("Select countries", countries, default=countries[:min(5, len(countries))])
if selected:
    country_data = subset[subset["Country name"].isin(selected)]
    fig_country = px.line(country_data, x="Year", y=TARGET, color="Country name", markers=True)
    st.plotly_chart(fig_country, width="stretch")

available_predictors = [column for column in PREDICTORS if column in subset.columns]
if available_predictors:
    st.subheader("Pearson correlations with life evaluation")
    corr = correlation_table(subset, predictors=available_predictors)
    corr_display = corr.rename(columns={"factor": "Factor", "n": "N", "pearson_r": "Pearson r", "p_value": "p-value"})
    corr_display["p-value"] = corr["p_value"].map(
        lambda value: "<0.001" if value < 0.001 else f"{value:.3f}"
    )
    st.dataframe(corr_display, width="stretch", hide_index=True)
    fig_corr = px.bar(corr.sort_values("pearson_r"), x="pearson_r", y="factor", orientation="h",
                      labels={"pearson_r": "Pearson r", "factor": "Factor"})
    st.plotly_chart(fig_corr, width="stretch")

with st.expander("Dataset coverage and interpretation"):
    st.write(f"Worksheet: {SHEET_NAME}")
    st.write("The six explanatory variables have incomplete historical coverage in this worksheet. Correlations use pairwise complete observations for the selected years.")
    st.write("This dashboard is descriptive. Country-year observations are repeated measurements and should not be interpreted as independent causal evidence.")
    st.dataframe(subset.head(20), width="stretch")
