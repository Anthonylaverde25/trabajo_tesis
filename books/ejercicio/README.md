# California Housing — Data Engineering, EDA & Machine Learning Pipeline

Este proyecto contiene un pipeline completo y reproducible para la ingesta, limpieza, análisis exploratorio de datos (EDA) y modelado predictivo utilizando el dataset de **California Housing**. El enfoque principal es aplicar buenas prácticas de ingeniería de datos para mitigar sesgos por truncamiento (*right-censoring*), remover anomalías multivariantes y construir modelos robustos de machine learning.

## Estructura del Proyecto

La estructura actual y optimizada del proyecto es la siguiente:

```text
ejercicio/
├── .gitignore                      # Archivos y carpetas excluidos del control de versiones (git)
├── california_housing_analysis.ipynb # Jupyter Notebook con el pipeline completo paso a paso
├── requirements.txt                # Dependencias del proyecto
└── README.md                       # Documentación del proyecto (este archivo)
```

## Fases del Pipeline

El análisis en el notebook `california_housing_analysis.ipynb` está estructurado en 8 fases clave:

1. **Setup & Ingesta:** Carga del dataset oficial `california_housing` mediante scikit-learn y exploración inicial de dimensiones y valores nulos.
2. **Auditoría Diagnóstica:** Inspección de los momentos estadísticos (curtosis, asimetría) y límites de las variables críticas de ocupación.
3. **Mitigación de Datos Truncados:** Tratamiento del tope artificial en la variable objetivo `MedHouseVal` (truncada en 5.0) y análisis de su efecto en la correlación.
4. **Detección y Remoción de Outliers:** Identificación y limpieza de outliers multivariantes en base a cuantiles extremos de variables físicas (`AveRooms`, `AveBedrms`, `AveOccup`).
5. **Análisis Distribucional:** Visualización detallada de la distribución de las variables limpias frente a las originales.
6. **Reporte de Calidad Final:** Resumen comparativo del dataset antes y después del proceso de limpieza.
7. **Preprocesamiento y Modelado Predictivo:** División del dataset, escalado de variables y entrenamiento de modelos regresores (Regresión Lineal y Random Forest).
8. **Evaluación y Auditoría del Modelo:** Comparación del rendimiento de los modelos en base a métricas estándar de regresión ($R^2$, RMSE, MAE).

## Requisitos y Configuración del Entorno

Para ejecutar este proyecto de forma local, se recomienda crear un entorno virtual e instalar las dependencias requeridas.

### 1. Clonar el repositorio (o descargar la carpeta)
```bash
git clone <url-del-repositorio>
cd ejercicio
```

### 2. Crear y activar un entorno virtual
En macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```
En Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instalar las dependencias
```bash
pip install -r requirements.txt
```

### 4. Iniciar Jupyter
Puedes abrir el notebook usando Jupyter Notebook o JupyterLab:
```bash
jupyter notebook california_housing_analysis.ipynb
```
O simplemente abrir el proyecto en VS Code (con la extensión de Jupyter instalada) y seleccionar el kernel de `.venv`.
