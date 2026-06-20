# Entorno de Análisis de Datos - Online Retail II

Este entorno ha sido configurado con un entorno virtual de Python (`.venv`) que incluye todas las librerías necesarias para correr Jupyter Notebooks, procesar datos con Pandas y crear gráficos/visualizaciones.

## Librerías Instaladas
* **jupyter / jupyterlab**: Para ejecutar y editar notebooks interactivos.
* **pandas**: Para manipulación y análisis de estructuras de datos.
* **openpyxl**: Para que Pandas pueda leer archivos de Excel (`.xlsx`), como el archivo `online_retail_II.xlsx` en este directorio.
* **matplotlib** & **seaborn**: Para visualización de datos y creación de gráficos estéticos.
* **ipykernel**: Para registrar el entorno virtual como un kernel disponible en Jupyter.

---

## Cómo Iniciar Jupyter

Tienes dos opciones para ejecutar Jupyter desde la terminal:

### Opción 1: Ejecución Directa (Recomendada)
Puedes abrir Jupyter directamente sin activar manualmente el entorno virtual:

* **Para abrir Jupyter Notebook:**
  ```bash
  .venv/bin/jupyter notebook
  ```
* **Para abrir Jupyter Lab (interfaz más moderna):**
  ```bash
  .venv/bin/jupyter lab
  ```

### Opción 2: Activando el Entorno Virtual
Si prefieres activar el entorno primero para usar comandos directos de Python o pip:

1. Activa el entorno virtual:
   ```bash
   source .venv/bin/activate
   ```
2. Inicia Jupyter:
   ```bash
   jupyter notebook
   # o bien:
   jupyter lab
   ```
3. Cuando termines, puedes desactivar el entorno con:
   ```bash
   deactivate
   ```

---

## Kernel de Jupyter en VS Code / Editores externos
Hemos registrado este entorno virtual como un kernel global en tu sistema con el nombre:
**`Python (online_retails_2)`**

Si usas VS Code o algún otro editor que soporte Notebooks directamente, simplemente abre el archivo [exploracion.ipynb](file:///Users/anthonylaverde/Desktop/online_retails_2/exploracion.ipynb) y en la esquina superior derecha selecciona este kernel para ejecutar las celdas.

---

## Estructura del Proyecto
* [online_retail_II.xlsx](file:///Users/anthonylaverde/Desktop/online_retails_2/online_retail_II.xlsx): Archivo de datos original.
* [exploracion.ipynb](file:///Users/anthonylaverde/Desktop/online_retails_2/exploracion.ipynb): Notebook de ejemplo listo para ejecutar.
* [requirements.txt](file:///Users/anthonylaverde/Desktop/online_retails_2/requirements.txt): Listado de paquetes de Python instalados.
