<div align="center">

<img src="assets/readme/six-seven-banner.svg" alt="Six Seven Analytics — The Happiness Data Project" width="100%">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-EDA-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Project](https://img.shields.io/badge/Project-v1.2-7B2CBF?style=for-the-badge)

### Happiness is also measured by what we cannot observe

**Keep calm and trust the data.**

[Exploratory notebook](notebooks/THE_HAPPINESS_DATA_PROJECT_01_exploracion.ipynb) · [Main report (PDF)](reports/The_Happiness_Data_Project_Six_Seven_Analytics.pdf) · [Dataset source](https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx)

</div>

---

## About the project

**THE HAPPINESS DATA PROJECT** is an exploratory and statistical analysis based on the *World Happiness Report 2026*. It studies how life evaluation varies across countries and how it is descriptively associated with six explanatory factors: GDP per capita, social support, healthy life expectancy, freedom to make life choices, generosity, and perceptions of corruption.

A central methodological question is the uneven availability of data. The six explanatory variables are not available in this worksheet for 2011–2018, so joint analysis focuses on 2019–2025.

## Research question

> What can we learn about life evaluation and its relationship with explanatory factors when data availability constrains the questions we can answer?

## Dataset and source

| Item | Description |
|---|---|
| Source | World Happiness Report 2026 |
| Workbook | `WHR26_Data_Figure_2.1.xlsx` |
| Worksheet | `Data for Figure 2.1 (2011–2025)` |
| Records | 2,116 |
| Variables | 13 |
| Countries | 168 |
| Available years | 14 |
| Missing year | 2013 |

The original workbook is downloaded from the official source at runtime and is not stored in this repository.

## Key findings — version 1.1 analysis

### Pearson correlations

Across 1,013 complete observations from 157 countries in 2019–2025, correlations with life evaluation were: social support (0.705), GDP per capita (0.681), healthy life expectancy (0.660), freedom (0.491), perceptions of corruption (0.427), and generosity (0.033).

These are descriptive correlations. Repeated observations from the same country mean that conventional observation-level tests require careful interpretation.

### Multiple linear regression

The model uses country means for 133 countries with complete coverage throughout 2019–2025. R² is 0.8174 and adjusted R² is 0.8087, with HC3 robust standard errors. Standardized coefficients were 0.4050 for social support, 0.2418 for freedom, 0.2104 for healthy life expectancy, 0.1434 for GDP per capita, 0.1129 for perceptions of corruption, and 0.0096 for generosity. These are partial associations, not causal effects. Interpretation of the corruption variable depends on the dataset's coding.

### Diagnostics and robustness

- Maximum VIF: 4.648.
- Correlations were compared between countries and within countries.
- Correlation stability was checked across samples of 157 and 133 countries.
- Residuals depart from normality, particularly in the tails. HC3 addresses heteroskedasticity but does not resolve every specification limitation.

## Visualizations

![Life evaluation over time](reports/figures/evolucion_felicidad.png)

![Social support by happiness level](reports/figures/apoyo_social_niveles.png)

![Data coverage](reports/figures/cobertura_datos.png)

![Pearson correlation matrix](reports/figures/matriz_correlaciones.png)

## Methodology

The workflow includes dataset inspection, coverage analysis, missing-value and duplicate auditing, IQR-based outlier review, filtering and aggregation, Pearson correlation analysis with Holm correction, between-country and within-country comparisons, multiple linear regression on country means, VIF and residual diagnostics, HC3 robust standard errors, visualization, and documentation of limitations.

The reusable implementation is in `src/`. The original Colab notebook remains available for the full documented workflow.

## Repository structure

```text
assets/readme/       README graphics
app/                 Streamlit dashboard
src/                 Reusable data and modelling functions
tests/               Tests for reusable modules
notebooks/           Exploratory notebook and local-run guide
reports/figures/     Project visualizations
reports/              PDF reports
environment.yml       Conda environment
requirements.txt      Python dependencies
README.md             Main README (Spanish)
README_EN.md          Full English README
```

## Run locally (without Google Drive)

### Conda

```bash
conda env create -f environment.yml
conda activate happiness-data-project
python -c "from src.data import download_dataset; print(download_dataset('data/raw/world_happiness_2026.xlsx'))"
streamlit run app/streamlit_app.py
```

### pip

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python -c "from src.data import download_dataset; print(download_dataset('data/raw/world_happiness_2026.xlsx'))"
streamlit run app/streamlit_app.py
```

The dashboard downloads the official Excel workbook on first run and caches it locally under `data/raw/`. No Google Drive mount or Colab-specific package is required. The original notebook is still Colab-oriented; see [the local execution guide](notebooks/README_LOCAL.md) for the local workflow.

Run module tests with `python -m pytest`.

## Limitations and responsible interpretation

- Explanatory-variable coverage is not homogeneous across 2011–2025.
- Observation-level correlations include repeated country measurements.
- The regression is restricted to 133 countries with complete coverage; results may not generalize to all countries.
- Residuals show deviations from normality, especially in the tails.
- HC3 standard errors do not correct omitted-variable bias, selection bias, or establish causality.
- Low, medium, and high categories are project-defined classifications.
- The coding of perceptions of corruption should be checked before interpreting its coefficient sign.

---

<div align="center">

**SIX SEVEN ANALYTICS**

*We are not six people working separately; we are a team building seven times more possibilities.*

**Keep calm and trust the data.**

</div>
