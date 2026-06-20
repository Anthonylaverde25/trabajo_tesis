# Plan de Implementación: Catalogación de Libros de Referencia en GEMINI.md (EJECUTADO)

## Decisiones y Acuerdos de Diseño
1. **Catálogo de Libros:** Identificaremos las obras basándonos en sus metadatos y nombres de archivo. Añadiremos una subsección específica dentro del apartado **6. Estructura de Directorios del Proyecto** de `GEMINI.md`, reemplazando el marcador `└── TODOS LOS LIBROS...`.
2. **Acceso Controlado:** Se mantendrá la regla de no abrir ni procesar estos archivos PDF directamente sin tu autorización explícita (para optimizar recursos), pero sabremos exactamente qué libros tenemos disponibles y su contenido temático general.

---

## Proposed Changes

### Configuración del Proyecto

#### [MODIFY] [GEMINI.md](file:///Users/anthonylaverde/Desktop/online_retails_2/GEMINI.md)
* Modificar la sección **6. Estructura de Directorios del Proyecto** para listar detalladamente cada uno de los libros identificados en la carpeta `books/`, asociando el nombre físico del archivo PDF con su título y autores.

La sección de `books/` en el árbol de directorios quedará documentada de la siguiente forma:
```text
├── books/                     # Literatura científica y de apoyo (¡REGLA: CONSULTAR ANTES DE ACCEDER!)
│   ├── Bruce, Bruce (2017) - Practical Statistics for Data Scientists.pdf (Estadística práctica)
│   ├── Richard I. Levin - Estadistica-para-administracion-y-economia.pdf (Estadística básica y descriptiva)
│   ├── Aurélien Géron - Hands-On_Machine_Learning_with_Scikit-Learn-Keras-and-TensorFlow-2nd-Edition-Aurelien-Geron.pdf (ML práctico)
│   ├── Gareth James et al. - ISLP_website.pdf (An Introduction to Statistical Learning in Python)
│   ├── Ciencia de Datos - LibroCienciaDeLosDatos.pdf (Fundamentos teóricos en español)
│   ├── Wes McKinney - Python-for-Data-Analysis.pdf (Manipulación con Pandas y Numpy)
│   ├── Francesco Ricci et al. - Recommender_systems_handbook.pdf (Sistemas de recomendación avanzada)
│   ├── Jiawei Han et al. - Data Mining. Concepts and Techniques-3rd-Edition.pdf (Minería de datos avanzada y reglas de asociación)
│   ├── César Pérez López - Minería de datos: Técnicas y herramientas (pdfcoffee...) (Conceptos y herramientas en español)
│   ├── handson-ml3/           # Repositorio de código y libretas de la 3ra edición de Hands-On ML
│   └── ejercicio/             # Directorio auxiliar de ejercicios prácticos
```

---

## Verification Plan
1. Comprobar que la lista en [GEMINI.md](file:///Users/anthonylaverde/Desktop/online_retails_2/GEMINI.md) corresponda exactamente a los nombres físicos de los archivos PDF presentes en la carpeta [books/](file:///Users/anthonylaverde/Desktop/online_retails_2/books).
2. Verificar la legibilidad y formato de la modificación en `GEMINI.md`.
