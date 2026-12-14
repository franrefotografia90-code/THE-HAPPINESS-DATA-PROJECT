<div align="center">

<img src="assets/readme/six-seven-banner.svg" alt="Six Seven Analytics — The Happiness Data Project" width="100%">

<br>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-EDA-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Project](https://img.shields.io/badge/Project-v1.3_review-7B2CBF?style=for-the-badge)

### Happiness is also measured by what we cannot observe

**Keep calm and trust the data.**

[Exploratory notebook](notebooks/THE_HAPPINESS_DATA_PROJECT_01_exploracion.ipynb) · [Main report (PDF)](reports/The_Happiness_Data_Project_Six_Seven_Analytics.pdf) · [Interactive dashboard](#interactive-dashboard) · [Official dataset](https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx)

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

The original workbook is not stored in the repository. The data modules and dashboard download it from the [official source](https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx) when needed.

## Key findings — baseline analysis

The statistical results below belong to the project's documented analysis and were reproduced in the local development environment for the v1.2 candidate branch.

### Pearson correlations

Across 1,013 complete observations from 157 countries in 2019–2025, correlations with life evaluation were:

| Factor | Pearson correlation (r) |
|---|---:|
| Social support | **0.705** |
| GDP per capita | **0.681** |
| Healthy life expectancy | **0.660** |
| Freedom | **0.491** |
| Perceptions of corruption | **0.427** |
| Generosity | **0.033** |

These are descriptive correlations. Repeated observations from the same country mean that conventional observation-level tests require careful interpretation.

**Dashboard methodology note (v1.3 under review):** interactive correlations are calculated across country-level means for the selected period, with one observation per country and pairwise sample sizes. They are presented as descriptive associations without p-values and do not replace an inferential model with country-clustered standard errors. The historical results above belong to the baseline notebook analysis and are not directly interchangeable with this dashboard view.

### Multiple linear regression

The model uses country means for **133 countries with seven complete yearly observations** throughout 2019–2025.

| Metric | Result |
|---|---:|
| R² | **0.8174** |
| Adjusted R² | **0.8087** |
| Countries included | **133** |
| Standard errors | **HC3 robust** |

| Factor | Standardized coefficient | p (HC3) |
|---|---:|---:|
| Social support | **0.4050** | < 0.001 |
| Freedom | **0.2418** | < 0.001 |
| Healthy life expectancy | **0.2104** | 0.0415 |
| GDP per capita | 0.1434 | 0.1244 |
| Perceptions of corruption | 0.1129 | 0.0148 |
| Generosity | 0.0096 | 0.8318 |

These coefficients represent standardized partial associations, not causal effects. The corruption-perception variable measures whether respondents perceive corruption as widespread in government or business; higher values indicate greater perceived corruption. The positive coefficient in this project model must not be interpreted as greater trust or as causal evidence.

### Diagnostics and robustness

- Maximum VIF: **4.648**; no severe multicollinearity is indicated under the commonly used threshold of 5.
- Correlations were compared between countries and within countries.
- Correlation stability was checked across samples of 157 and 133 countries.
- Residuals depart from normality, particularly in the tails. HC3 addresses heteroskedasticity but does not resolve every specification limitation.

## Visualizations

The dashboard adds a reference band built from the mean of the lower and upper limits published for each country. It is not a confidence interval for the global mean.

The dashboard also includes a selectable annual country ranking with each country's published life evaluation and lower/upper limits.

![Life evaluation over time](reports/figures/evolucion_felicidad.png)

![Social support by happiness level](reports/figures/apoyo_social_niveles.png)

![Data coverage](reports/figures/cobertura_datos.png)

![Pearson correlation matrix](reports/figures/matriz_correlaciones.png)

## Methodology

The workflow includes dataset inspection, coverage analysis, missing-value and duplicate auditing, IQR-based outlier review, filtering and aggregation, Pearson correlation analysis with Holm correction, between-country and within-country comparisons, multiple linear regression on country means, VIF and residual diagnostics, HC3 robust standard errors, visualization, and documentation of limitations.

Reusable data and modelling functions are in `src/`; the interactive application is in `app/`, and automated tests are in `tests/`.

**Technology stack:** Python 3.11, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Statsmodels, Scikit-learn, Streamlit, and Plotly.

## Repository structure

```text
THE-HAPPINESS-DATA-PROJECT/
├── app/
│   └── streamlit_app.py
├── assets/readme/       README graphics and visual identity
├── data/raw/            Local downloaded dataset (not versioned)
├── notebooks/           Exploratory notebook and local-run guide
├── reports/             PDF reports and figures/
├── src/                 Reusable data and modelling modules
├── tests/               Automated tests
├── .gitignore
├── environment.yml      Conda environment
├── requirements.txt     Python dependencies
├── README.md            Main README (Spanish)
└── README_EN.md         English README
```

## Run locally (without Google Drive)

The recommended setup uses **Conda and Python 3.11**. No Google Drive mount is required.

### 1. Create and activate the environment

```powershell
conda env create -f environment.yml
conda activate happiness-data-project
```

### 2. Download the official dataset

```powershell
python -c "from src.data import download_dataset; print(download_dataset('data/raw/world_happiness_2026.xlsx'))"
```

The workbook is stored locally under `data/raw/` and is not committed to the repository.

### 3. Launch the dashboard

```powershell
streamlit run app/streamlit_app.py
```

### 4. Run automated tests

```powershell
python -m pytest -q
```

The current test suite contains seven automated tests covering data cleaning, correlations, regression completeness, year handling, and duplicate safeguards.

### pip alternative

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
streamlit run app/streamlit_app.py
```

The original exploratory notebook remains available and is still oriented toward Google Colab. For the local workflow, see the [local execution guide](notebooks/README_LOCAL.md).

## Interactive dashboard

The Streamlit dashboard provides interactive exploration of time trends, country comparisons, correlations, and data coverage.

Follow the local setup instructions above to launch it. If the official workbook is not present locally, the dashboard downloads it and caches the data for the session.

## Documentation

- **[Main report — Six Seven Analytics](reports/The_Happiness_Data_Project_Six_Seven_Analytics.pdf)**
- [Technical report](reports/informe_tecnico.pdf)
- [Team guide answers](reports/respuestas_guia.pdf)
- [Local execution guide](notebooks/README_LOCAL.md)
- [Spanish documentation](README.md)

## Limitations and responsible interpretation

- Explanatory-variable coverage is not homogeneous across 2011–2025.
- Observation-level correlations include repeated country measurements.
- Pairwise correlations can use different sample sizes depending on the variable.
- The regression is restricted to 133 countries with complete coverage; results may not generalize to all countries.
- Residuals show deviations from normality, especially in the tails.
- HC3 standard errors do not correct omitted-variable bias, selection bias, or establish causality.
- Low, medium, and high categories are project-defined classifications.
- Higher values in `Perceptions of corruption` indicate greater perceived corruption, not greater trust. The positive coefficient in the project's own model requires caution and must not be read causally.
- Aggregated chart bands are references built from published country-level limits; they are not confidence intervals for aggregated means.

---

<div align="center">

**SIX SEVEN ANALYTICS**

*We are not six people working separately; we are a team building seven times more possibilities.*

**Keep calm and trust the data.**

</div>
