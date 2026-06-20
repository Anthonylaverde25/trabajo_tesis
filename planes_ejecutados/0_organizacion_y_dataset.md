# Plan de Implementación: Actualización del Dataset y Organización de Directorios (EJECUTADO)

## Decisiones y Acuerdos de Diseño
Con base en tus indicaciones, hemos acordado:
1. **Espacio Dedicado para el TFI (Tesis):** Crearemos la carpeta `reports/TFI/` dedicada exclusivamente a alojar tu tesis y su progreso. Moveremos allí el archivo `TFI_V5_AnthonyLaverde.pdf` para que sea nuestro centro de redacción y consulta.
2. **Notebooks del Proyecto:** Mantendremos los archivos `exploracion.ipynb` y `analisis_exploratorio.ipynb` en la raíz sin tocarlos. Crearemos el directorio `notebooks/` donde iremos colocando de forma ordenada las libretas oficiales del proyecto (comenzando con `1_eda.ipynb` cuando sea el momento).

---

## Proposed Changes

### Configuración del Proyecto
* **[MODIFY] GEMINI.md**: Actualizar el Punto 4 y Punto 6.
* **[NEW] planes_ejecutados/**: Creación de la carpeta para almacenar los planes que completemos.
* **[NEW] books/**: Creación de la carpeta para literatura de apoyo.
* **[NEW] notebooks/**: Creación de la carpeta para organizar los Jupyter Notebooks oficiales del proyecto.
* **[NEW] reports/TFI/**: Creación de la carpeta exclusiva y dedicada para el TFI (Tesis) y reubicación de `TFI_V5_AnthonyLaverde.pdf`.
* **[NEW] src/**: Creación de la carpeta de código fuente de Python modular y sus archivos de inicialización y plantillas (`__init__.py`, `data_loader.py`, `features.py`, `visualization.py`).
* **[NEW] reports/figures/**: Creación de la carpeta para figuras.
* **[NEW] reports/draft_tesis.md**: Creación de plantilla para borrador.

---

## Verification Plan
1. Verificar que la estructura de directorios se corresponda exactamente con la indicada.
2. Comprobar que el archivo `GEMINI.md` contenga las especificaciones exactas del dataset real.
