<div align="center">

<img src="assets/readme/six-seven-banner.svg" alt="Six Seven Analytics — The Happiness Data Project" width="100%">

<br>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-EDA-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Project](https://img.shields.io/badge/Project-v1.3_review-7B2CBF?style=for-the-badge)
![Focus](https://img.shields.io/badge/Focus-Data_Analysis-5A189A?style=for-the-badge)

### La felicidad también se mide por lo que no podemos observar

**Keep calm and trust the data.**

[Notebook exploratorio](notebooks/THE_HAPPINESS_DATA_PROJECT_01_exploracion.ipynb) · [Informe principal (PDF)](reports/The_Happiness_Data_Project_Six_Seven_Analytics.pdf) · [Dashboard interactivo](#dashboard-interactivo) · [Dataset oficial](https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx)

</div>

---

<img src="assets/readme/section-project.svg" alt="01 — El proyecto" width="100%">

## Sobre el proyecto

**THE HAPPINESS DATA PROJECT** es un proyecto de análisis exploratorio y estadístico basado en el *World Happiness Report 2026*. Estudia la evolución de la evaluación de vida de distintos países y su relación descriptiva con seis factores explicativos:

- PIB per cápita.
- Apoyo social.
- Esperanza de vida saludable.
- Libertad para tomar decisiones.
- Generosidad.
- Percepciones de corrupción.

La investigación incorpora una cuestión metodológica central: **la disponibilidad desigual de datos condiciona las preguntas que podemos responder**. Los seis factores explicativos no tienen cobertura en esta hoja entre 2011 y 2018; el análisis conjunto se concentra, por ello, en 2019–2025.

## Pregunta de investigación

> ¿Qué podemos conocer sobre la evolución de la evaluación de vida y su relación con los factores explicativos, teniendo en cuenta las limitaciones de disponibilidad de datos?

<img src="assets/readme/section-dataset.svg" alt="02 — Dataset y alcance" width="100%">

## Dataset y fuente

| Elemento | Descripción |
|---|---|
| Fuente | World Happiness Report 2026 |
| Archivo | `WHR26_Data_Figure_2.1.xlsx` |
| Hoja | `Data for Figure 2.1 (2011–2025)` |
| Registros | 2.116 |
| Variables | 13 |
| Países | 168 |
| Años disponibles | 14 |
| Año ausente | 2013 |

El archivo original no se almacena en el repositorio. Los módulos de datos y el dashboard lo descargan desde la [fuente oficial](https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx) cuando es necesario.

<img src="assets/readme/section-findings.svg" alt="03 — Resultados destacados" width="100%">

## Resultados destacados — análisis base

Los resultados estadísticos que se presentan a continuación corresponden al análisis documentado en el informe del proyecto y se han reproducido en el entorno local de desarrollo de la rama v1.2 candidata.

### Evolución de la evaluación de vida

La media de evaluación de vida de los países disponibles pasa de **5,392 en 2011** a **5,650 en 2025**. La evolución presenta fluctuaciones intermedias y el número de países observados cambia según el año.

### Correlaciones de Pearson

En las 1.013 observaciones completas de 157 países para 2019–2025, las correlaciones con la evaluación de vida son:

| Factor | Correlación (r) |
|---|---:|
| Apoyo social | **0,705** |
| PIB per cápita | **0,681** |
| Esperanza de vida saludable | **0,660** |
| Libertad | **0,491** |
| Percepciones de corrupción | **0,427** |
| Generosidad | **0,033** |

Estas correlaciones son descriptivas. Las pruebas convencionales por observación pueden verse afectadas por la repetición de países en distintos años; se interpretan como resultados exploratorios.

**Nota metodológica del dashboard (v1.3 en revisión):** las correlaciones interactivas se calculan entre medias nacionales del periodo seleccionado, con una observación por país y tamaños muestrales por pares. Se muestran como asociaciones descriptivas y sin p-valores; no sustituyen un modelo inferencial con errores agrupados por país. Los resultados históricos de la tabla anterior pertenecen al análisis base del notebook y no son directamente intercambiables con esta vista.

### Regresión lineal múltiple

El modelo se estimó sobre las medias nacionales de **133 países con siete observaciones completas** en 2019–2025.

| Indicador | Resultado |
|---|---:|
| R² | **0,8174** |
| R² ajustado | **0,8087** |
| Países incluidos | **133** |
| Errores estándar | **Robustos HC3** |

| Factor | Coeficiente estandarizado | p (HC3) |
|---|---:|---:|
| Apoyo social | **0,4050** | < 0,001 |
| Libertad | **0,2418** | < 0,001 |
| Esperanza de vida saludable | **0,2104** | 0,0415 |
| PIB per cápita | 0,1434 | 0,1244 |
| Percepciones de corrupción | 0,1129 | 0,0148 |
| Generosidad | 0,0096 | 0,8318 |

Los coeficientes representan asociaciones parciales estandarizadas, no efectos causales. La variable de percepciones de corrupción mide la percepción de que la corrupción está extendida en el gobierno o las empresas; un valor mayor indica mayor percepción de corrupción. El coeficiente positivo obtenido en este modelo no debe interpretarse como mayor confianza ni como evidencia causal.

### Diagnóstico y robustez

- VIF máximo: **4,648**; no se detecta multicolinealidad severa con el umbral orientativo de 5.
- Se compararon correlaciones entre países y dentro de cada país.
- Se comprobó la estabilidad de las correlaciones entre muestras de 157 y 133 países.
- Los residuos muestran desviaciones de normalidad, especialmente en las colas. HC3 aporta robustez frente a heterocedasticidad, pero no resuelve todas las limitaciones de especificación.

<img src="assets/readme/section-visuals.svg" alt="04 — Visualizaciones" width="100%">

## Visualizaciones

### Evolución de la evaluación media de vida

El dashboard añade una banda de referencia calculada a partir de las medias de los límites inferior y superior publicados para cada país. No es un intervalo de confianza de la media global.

![Evolución de la evaluación media de vida](reports/figures/evolucion_felicidad.png)

### Ranking anual de evaluación de vida

El dashboard incorpora un ranking seleccionable por año, con la evaluación nacional publicada y sus límites inferior y superior.

### Apoyo social según nivel de felicidad

![Apoyo social por nivel de felicidad](reports/figures/apoyo_social_niveles.png)

### Cobertura de los factores explicativos

![Cobertura de datos](reports/figures/cobertura_datos.png)

### Matriz de correlaciones

![Matriz de correlaciones de Pearson](reports/figures/matriz_correlaciones.png)

<img src="assets/readme/section-method.svg" alt="05 — Metodología" width="100%">

## Metodología

El proyecto sigue un flujo de análisis reproducible:

1. Reconocimiento del dataset y de su estructura.
2. Exploración estadística y estudio de la cobertura temporal.
3. Auditoría de valores ausentes, duplicados, tipos y valores atípicos mediante IQR.
4. Filtrado, agrupación y creación de la variable `Nivel_felicidad`.
5. Análisis de correlaciones de Pearson y corrección de Holm.
6. Comparación de asociaciones entre países y dentro de cada país.
7. Regresión lineal múltiple sobre medias nacionales, diagnóstico VIF, residuos y errores robustos HC3.
8. Visualización, interpretación y documentación de limitaciones.

La implementación reutilizable está organizada en `src/`; la aplicación interactiva se encuentra en `app/` y las pruebas automatizadas en `tests/`.

**Tecnologías:** Python 3.11, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Statsmodels, Scikit-learn, Streamlit y Plotly.

<img src="assets/readme/section-structure.svg" alt="06 — Estructura del repositorio" width="100%">

## Estructura del repositorio

```text
THE-HAPPINESS-DATA-PROJECT/
├── app/
│   └── streamlit_app.py
├── assets/
│   └── readme/
│       └── gráficos e identidad visual del README
├── data/
│   └── raw/                  Dataset descargado (local, no versionado)
├── notebooks/
│   ├── THE_HAPPINESS_DATA_PROJECT_01_exploracion.ipynb
│   └── README_LOCAL.md
├── reports/
│   ├── The_Happiness_Data_Project_Six_Seven_Analytics.pdf
│   ├── informe_tecnico.pdf
│   ├── respuestas_guia.pdf
│   └── figures/
├── src/
│   ├── data.py
│   └── modeling.py
├── tests/
│   └── test_src.py
├── .gitignore
├── environment.yml
├── requirements.txt
├── README.md
└── README_EN.md
```

<img src="assets/readme/section-run.svg" alt="07 — Cómo ejecutar" width="100%">

## Cómo ejecutar el proyecto

El flujo recomendado utiliza **Conda y Python 3.11**. No necesita Google Drive ni montar unidades externas.

### 1. Crear y activar el entorno

```powershell
conda env create -f environment.yml
conda activate happiness-data-project
```

### 2. Descargar el dataset oficial

```powershell
python -c "from src.data import download_dataset; print(download_dataset('data/raw/world_happiness_2026.xlsx'))"
```

El archivo se guarda localmente en `data/raw/` y no se incorpora al repositorio.

### 3. Ejecutar el dashboard

```powershell
streamlit run app/streamlit_app.py
```

### 4. Ejecutar las pruebas

```powershell
python -m pytest -q
```

La batería actual contiene siete pruebas automatizadas para limpieza, correlaciones, integridad de la regresión, cobertura temporal y detección de duplicados.

### Alternativa con pip

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
streamlit run app/streamlit_app.py
```

El notebook exploratorio original continúa disponible y conserva su orientación a Google Colab. Para el flujo local del proyecto, consulta la [guía de ejecución local](notebooks/README_LOCAL.md).

## Dashboard interactivo

El dashboard de Streamlit permite explorar la evolución temporal, comparar países, consultar correlaciones y revisar la cobertura de datos desde una interfaz interactiva.

Para iniciarlo, sigue las instrucciones de ejecución local anteriores. El dashboard descarga el Excel oficial cuando no está disponible en el directorio local y utiliza caché para evitar descargas repetidas durante la sesión.

## Documentación

- **[Informe principal — Six Seven Analytics](reports/The_Happiness_Data_Project_Six_Seven_Analytics.pdf)**
- [Informe técnico](reports/informe_tecnico.pdf)
- [Respuestas a la guía de equipos](reports/respuestas_guia.pdf)
- [Guía de ejecución local](notebooks/README_LOCAL.md)
- [English documentation](README_EN.md)

<img src="assets/readme/section-limitations.svg" alt="08 — Limitaciones" width="100%">

## Limitaciones e interpretación responsable

- La cobertura de los factores explicativos no es homogénea durante 2011–2025.
- El análisis de correlación por observación contiene medidas repetidas por país.
- Las correlaciones por pares pueden utilizar tamaños muestrales distintos según la variable.
- La regresión utiliza 133 países con cobertura completa; los resultados no representan necesariamente a todos los países.
- Los residuos presentan desviaciones respecto a la normalidad, especialmente en las colas.
- HC3 aborda la heterocedasticidad, pero no corrige variables omitidas, sesgos de selección ni causalidad.
- Los niveles bajo, medio y alto son una clasificación definida por el equipo.
- Un valor más alto en `Perceptions of corruption` indica mayor percepción de corrupción, no mayor confianza. El coeficiente positivo del modelo propio requiere cautela y no debe leerse causalmente.
- Las bandas agregadas de los gráficos son referencias construidas a partir de límites nacionales publicados; no son intervalos de confianza de medias agregadas.

---

<div align="center">

**SIX SEVEN ANALYTICS**

*No somos seis personas trabajando por separado, somos un equipo construyendo siete veces más posibilidades.*

**Keep calm and trust the data.**

</div>

---

## English documentation

A complete English version of this project overview is available in **[README_EN.md](README_EN.md)**.
