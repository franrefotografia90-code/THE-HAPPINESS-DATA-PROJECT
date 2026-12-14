# THE HAPPINESS DATA PROJECT

### La felicidad también se mide por lo que no podemos observar

**Proyecto de análisis exploratorio de datos | World Happiness Report 2026**  
**Equipo:** Six Seven Analytics  
**Lema:** *Keep calm and trust the data.*

---

## Sobre el proyecto

Este proyecto analiza la evolución de la evaluación de vida en distintos países y explora su relación descriptiva con seis factores explicativos del *World Happiness Report 2026*: PIB per cápita, apoyo social, esperanza de vida saludable, libertad, generosidad y percepción de la corrupción.

La investigación presta especial atención a la disponibilidad desigual de información. Los datos ausentes no son un detalle menor: condicionan qué comparaciones podemos realizar y hasta dónde podemos interpretar los resultados.

## Pregunta de investigación

**¿Qué podemos conocer sobre la evolución de la evaluación de vida y su relación con los factores explicativos, teniendo en cuenta las limitaciones de disponibilidad de datos?**

## Dataset y fuente

- **Fuente:** World Happiness Report 2026.
- **Archivo:** `WHR26_Data_Figure_2.1.xlsx`.
- **Hoja:** `Data for Figure 2.1 (2011–2025)`.
- **Datos analizados:** 2.116 registros, 13 variables y 168 países, con 14 años disponibles entre 2011 y 2025. El año 2013 no aparece en esta hoja.
- **Descarga oficial:** [WHR26_Data_Figure_2.1.xlsx](https://files.worldhappiness.report/WHR26_Data_Figure_2.1.xlsx).

El archivo original no se incluye en el repositorio: el notebook lo descarga desde la fuente oficial durante la ejecución.

## Principales resultados

1. La evaluación media de vida pasa de **5,392 en 2011** a **5,650 en 2025**, con fluctuaciones intermedias y distinto número de países observados cada año.
2. El grupo clasificado con nivel alto de felicidad presenta un apoyo social medio de **1,373**, frente a **0,781** en el grupo de nivel bajo. Se trata de una asociación descriptiva, no de una relación causal.
3. La cobertura de los seis factores explicativos es desigual: no hay datos para esos factores entre 2011 y 2018 en esta hoja; la cobertura mejora notablemente desde 2019.

## Visualizaciones

### Evolución de la evaluación media de vida

![Evolución de la evaluación media de vida](reports/figures/evolucion_felicidad.png)

### Apoyo social según nivel de felicidad

![Apoyo social por nivel](reports/figures/apoyo_social_niveles.png)

### Cobertura de los factores explicativos

![Cobertura de datos](reports/figures/cobertura_datos.png)

## Metodología

El trabajo sigue un flujo de análisis exploratorio:

1. Reconocimiento de la estructura, variables y cobertura temporal.
2. Exploración estadística y análisis de valores ausentes.
3. Auditoría de duplicados, tipos de datos y valores extremos mediante el rango intercuartílico (IQR).
4. Filtrado, agrupación y creación de una variable categórica de nivel de felicidad.
5. Visualización con Matplotlib y Seaborn.
6. Interpretación de resultados, conclusiones y limitaciones.

Las decisiones de limpieza se documentan en el notebook. Los valores extremos se conservan cuando no existe evidencia suficiente para considerarlos errores; tampoco se imputan automáticamente los valores ausentes.

## Estructura del repositorio

```text
THE-HAPPINESS-DATA-PROJECT/
├── notebooks/
│   └── THE_HAPPINESS_DATA_PROJECT_01_exploracion.ipynb
├── reports/
│   ├── The_Happiness_Data_Project_Six_Seven_Analytics.pdf
│   ├── informe_tecnico.pdf
│   ├── respuestas_guia.pdf
│   └── figures/
│       ├── evolucion_felicidad.png
│       ├── apoyo_social_niveles.png
│       └── cobertura_datos.png
├── .gitignore
├── README.md
└── requirements.txt
```

## Cómo ejecutar el proyecto

El notebook está preparado para **Google Colab** y utiliza Google Drive para almacenar los datos y resultados.

1. Abre `notebooks/THE_HAPPINESS_DATA_PROJECT_01_exploracion.ipynb` en Google Colab.
2. Ejecuta las celdas en orden y autoriza el acceso a Google Drive.
3. El notebook crea la estructura de carpetas, descarga el Excel oficial y realiza el análisis.

Para un entorno Python local, instala las dependencias con:

```bash
pip install -r requirements.txt
```

La conexión con Google Drive (`google.colab`) y la ruta `BASE_DIR` están pensadas para Colab y deben adaptarse para ejecutarlo localmente.

## Limitaciones

- Los resultados describen asociaciones y tendencias; no demuestran causalidad.
- Los factores explicativos no tienen cobertura homogénea durante todo el periodo.
- El número de países incluidos cambia entre años.
- Las medias por país se calculan sobre un número variable de observaciones.
- Los umbrales de clasificación de felicidad son una decisión analítica del proyecto.
- La causa de los valores ausentes no queda establecida por este análisis.

## Documentación

- [Informe principal — Six Seven Analytics](reports/The_Happiness_Data_Project_Six_Seven_Analytics.pdf)
- [Informe técnico completo](reports/informe_tecnico.pdf)
- [Respuestas a la guía de equipos](reports/respuestas_guia.pdf)

---

**Six Seven Analytics — Keep calm and trust the data.**
