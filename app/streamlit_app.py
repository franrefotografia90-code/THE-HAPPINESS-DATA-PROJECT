"""Streamlit dashboard for the World Happiness Report 2026 worksheet."""
from pathlib import Path
import sys

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data import SHEET_NAME, clean_dataset, download_dataset, load_dataset
from src.modeling import PREDICTORS, TARGET, country_mean_correlation_table

st.set_page_config(page_title="The Happiness Data Project", page_icon="🌍", layout="wide")
st.title("🌍 The Happiness Data Project")
st.caption("Six Seven Analytics · Keep calm and trust the data.")
st.markdown(
    "Exploración descriptiva de la evaluación de vida y sus factores explicativos. "
    "Las asociaciones observadas no demuestran causalidad."
)

@st.cache_data(show_spinner="Descargando / cargando el dataset oficial…")
def get_data() -> pd.DataFrame:
    path = download_dataset(ROOT / "data" / "raw" / "world_happiness_2026.xlsx")
    return clean_dataset(load_dataset(path, SHEET_NAME))

try:
    df = get_data()
except Exception as exc:  # show actionable information in the UI
    st.error(f"No se pudo cargar el dataset oficial: {exc}")
    st.stop()

required_columns = [TARGET, "Year", "Country name"]
missing_required = [column for column in required_columns if column not in df.columns]
if missing_required:
    st.error(f"Faltan columnas esperadas en la hoja oficial: {missing_required}")
    st.stop()

min_year, max_year = int(df["Year"].min()), int(df["Year"].max())
year_range = st.slider(
    "Periodo de análisis",
    min_value=min_year,
    max_value=max_year,
    value=(max(2019, min_year), max_year),
)
subset = df[df["Year"].between(*year_range)].copy()

col1, col2, col3 = st.columns(3)
col1.metric("Países", f"{subset['Country name'].nunique():,}")
col2.metric("Observaciones", f"{len(subset):,}")
col3.metric("Evaluación media de vida", f"{subset[TARGET].mean():.3f}")

st.subheader("Evolución de la evaluación de vida")
trend_columns = [TARGET, "Lower whisker", "Upper whisker"]
trend_source = subset.dropna(subset=["Year", TARGET]).copy()
trend = trend_source.groupby("Year").agg(
    mean_life_evaluation=(TARGET, "mean"),
    countries=("Country name", "nunique"),
    published_lower=("Lower whisker", "mean") if "Lower whisker" in trend_source else (TARGET, "min"),
    published_upper=("Upper whisker", "mean") if "Upper whisker" in trend_source else (TARGET, "max"),
).reset_index()

fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(
    x=trend["Year"], y=trend["published_upper"],
    mode="lines", line=dict(width=0), showlegend=False, hoverinfo="skip",
))
fig_trend.add_trace(go.Scatter(
    x=trend["Year"], y=trend["published_lower"],
    mode="lines", line=dict(width=0), fill="tonexty",
    fillcolor="rgba(100, 120, 180, 0.18)",
    name="Media de límites publicados (referencia)",
    hovertemplate="Año %{x}<br>Límite inferior medio: %{y:.3f}<extra></extra>",
))
fig_trend.add_trace(go.Scatter(
    x=trend["Year"], y=trend["mean_life_evaluation"],
    mode="lines+markers", name="Media entre países",
    customdata=trend[["countries"]],
    hovertemplate="Año %{x}<br>Media: %{y:.3f}<br>Países: %{customdata[0]}<extra></extra>",
))
fig_trend.update_layout(
    xaxis_title="Año",
    yaxis_title="Evaluación de vida (escala 0–10)",
    hovermode="x unified",
    legend_title="Serie",
)
st.plotly_chart(fig_trend, width="stretch")
st.caption(
    "La línea muestra la media simple de las evaluaciones nacionales disponibles. "
    "La banda sombreada resume las medias de los límites inferior y superior publicados "
    "por país; no es un intervalo de confianza de la media global."
)

st.subheader("Comparación y ranking de países")
ranking_year = st.selectbox(
    "Año del ranking",
    options=sorted(subset["Year"].dropna().astype(int).unique(), reverse=True),
)
ranking = subset.loc[subset["Year"].eq(ranking_year)].copy()
ranking = ranking.dropna(subset=[TARGET]).sort_values(TARGET, ascending=False)
if not ranking.empty:
    max_top_n = min(30, len(ranking))
    top_n = st.slider(
        "Países que mostrar",
        min_value=1,
        max_value=max_top_n,
        value=min(15, max_top_n),
    )
    ranking_view = ranking.head(top_n).sort_values(TARGET, ascending=True)
    fig_ranking = px.bar(
        ranking_view,
        x=TARGET,
        y="Country name",
        orientation="h",
        error_x=(
            (ranking_view["Upper whisker"] - ranking_view[TARGET]).clip(lower=0)
            if "Upper whisker" in ranking_view else None
        ),
        error_x_minus=(
            (ranking_view[TARGET] - ranking_view["Lower whisker"]).clip(lower=0)
            if "Lower whisker" in ranking_view else None
        ),
        hover_data=["Rank"] if "Rank" in ranking_view else None,
        labels={TARGET: "Evaluación de vida", "Country name": "País"},
        title=f"Top {top_n} · {ranking_year}",
    )
    st.plotly_chart(fig_ranking, width="stretch")
    st.caption(
        "Las barras muestran la evaluación media publicada y las barras de error representan "
        "los límites inferior y superior del WHR para cada país. No deben interpretarse como "
        "diferencias estadísticamente significativas cuando los intervalos se solapan."
    )

st.subheader("Correlaciones descriptivas entre países")
available_predictors = [column for column in PREDICTORS if column in subset.columns]
if available_predictors:
    corr = country_mean_correlation_table(
        subset,
        predictors=available_predictors,
        start_year=year_range[0],
        end_year=year_range[1],
    )
    labels = {
        PREDICTORS[0]: "PIB per cápita (log)",
        PREDICTORS[1]: "Apoyo social",
        PREDICTORS[2]: "Esperanza de vida saludable",
        PREDICTORS[3]: "Libertad para tomar decisiones",
        PREDICTORS[4]: "Generosidad",
        PREDICTORS[5]: "Percepciones de corrupción",
    }
    corr["factor_label"] = corr["factor"].map(labels).fillna(corr["factor"])
    corr_display = corr[["factor_label", "n_countries", "pearson_r"]].rename(
        columns={
            "factor_label": "Factor",
            "n_countries": "Países (N)",
            "pearson_r": "Pearson r",
        }
    )
    st.dataframe(
        corr_display.style.format({"Pearson r": "{:.3f}"}),
        width="stretch",
        hide_index=True,
    )
    fig_corr = px.bar(
        corr.sort_values("pearson_r"),
        x="pearson_r",
        y="factor_label",
        orientation="h",
        labels={"pearson_r": "Pearson r entre países", "factor_label": "Factor"},
        title="Asociación entre medias nacionales",
    )
    fig_corr.add_vline(x=0, line_dash="dash", line_color="gray")
    st.plotly_chart(fig_corr, width="stretch")
    st.caption(
        "Cada país aporta una sola media del periodo seleccionado. Los tamaños N pueden variar "
        "por disponibilidad de cada factor. No se muestran p-valores: esta vista es descriptiva "
        "y no sustituye un modelo inferencial con errores agrupados por país."
    )

with st.expander("Cobertura y lectura responsable"):
    st.write(f"Hoja analizada: {SHEET_NAME}")
    st.write(
        "Los seis factores explicativos no tienen cobertura homogénea en 2011–2018. "
        "Por ello, la comparación conjunta suele concentrarse en 2019–2025."
    )
    st.write(
        "Los factores 'Explained by' son componentes explicativos de la descomposición "
        "del World Happiness Report; no son estimaciones de efectos causales independientes."
    )
    st.write(
        "La variable 'Perceptions of corruption' recoge la percepción de que la corrupción "
        "está extendida en el gobierno o las empresas. Un valor mayor indica mayor percepción "
        "de corrupción; no debe interpretarse como mayor confianza."
    )
    st.write(
        "Las bandas del gráfico temporal y los intervalos del ranking corresponden a los "
        "límites publicados por el WHR. La banda agregada es una referencia visual y no un "
        "intervalo de confianza calculado para la media de países."
    )
    st.dataframe(subset.head(20), width="stretch")
