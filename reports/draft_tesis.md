# Trabajo Final de Integración (TFI): Borrador de Tesis

**Título Propuesto:** Análisis de Patrones de Compra y Segmentación de Clientes en el Comercio Electrónico utilizando Técnicas de Minería de Datos  
**Autor:** Anthony Laverde  
**Tutor Metodológico y Técnico (Asistente de IA):** PASCAL  

---

## 1. Introducción y Contexto del Negocio

El presente trabajo tiene como objetivo aplicar técnicas avanzadas de Minería de Datos y Ciencia de Datos bajo la metodología **CRISP-DM** para analizar el comportamiento transaccional de una empresa de comercio electrónico (retail en línea) registrada en el Reino Unido.

La empresa se enfoca principalmente en la venta de regalos únicos para toda ocasión, atendiendo tanto a clientes minoristas individuales como a mayoristas. El análisis busca identificar segmentos de clientes de alto valor, caracterizar su comportamiento y descubrir reglas de asociación entre productos para optimizar las estrategias de venta cruzada y retención.

---

## 2. Comprensión y Preparación de los Datos

Para este estudio se utiliza el dataset **Online Retail II** (`online_retail_II.xlsx`), el cual abarca transacciones reales ocurridas entre el **01 de diciembre de 2009 y el 09 de diciembre de 2011** (un periodo completo de dos años).

### 2.1 Pestañas del Archivo y Volumen de Datos
El archivo Excel consta de dos hojas de cálculo independientes que representan dos periodos anuales:
1. **`Year 2009-2010`**: Transacciones del primer año de registro.
2. **`Year 2010-2011`**: Transacciones del segundo año de registro.

### 2.2 Variables Analizadas
* **`Invoice`**: Número de factura de 6 dígitos que identifica de forma única cada transacción. Las facturas que comienzan con la letra 'C' indican transacciones anuladas/canceladas.
* **`StockCode`**: Código alfanumérico único para cada producto individual.
* **`Description`**: Descripción o nombre comercial del artículo.
* **`Quantity`**: Cantidad de unidades del producto adquiridas en la transacción. En transacciones canceladas, este valor es negativo.
* **`InvoiceDate`**: Fecha y hora exacta de la transacción.
* **`Price`**: Precio unitario del artículo en libras esterlinas (£).
* **`Customer ID`**: Identificador numérico único de 5 dígitos asignado al cliente.
* **`Country`**: País de origen o residencia del cliente.

---

## 3. Metodología de Análisis (CRISP-DM)

El proyecto se estructurará formalmente de la siguiente manera:

```mermaid
graph TD
    A[1. Comprensión del Negocio] --> B[2. Comprensión de los Datos]
    B --> C[3. Preparación de los Datos]
    C --> D[4. Modelado]
    D --> E[5. Evaluación]
    E --> F[6. Despliegue / Reporte]
```

### 3.1 Fase 1: Análisis Exploratorio de Datos (EDA)
* Inspección de tipos de datos, dimensiones y estadísticas descriptivas de cantidad y precio.
* Identificación de valores nulos (especialmente en `Customer ID`).
* Detección y tratamiento de valores atípicos (outliers).
* Estudio temporal de ventas y transacciones canceladas.

### 3.2 Fase 2: Segmentación de Clientes (Modelo RFM + Clustering K-Means)
* Ingeniería de variables para calcular **Recencia (R)**, **Frecuencia (F)** y **Valor Monetario (M)** para cada cliente.
* Transformación y normalización de variables RFM (por ejemplo, transformación logarítmica y escalamiento MinMax o Standard).
* Determinación del número óptimo de clusters $k$ utilizando el Método del Codo (Elbow Method) y el Análisis de Silueta (Silhouette Score).
* Perfilamiento y caracterización de los clusters resultantes.

### 3.3 Fase 3: Reglas de Asociación (Market Basket Analysis)
* Estructuración del historial de compras en una matriz binaria dispersa.
* Aplicación de algoritmos de minería de reglas (`Apriori` o `FP-Growth`).
* Evaluación y filtrado de reglas a través de métricas clave: **Soporte**, **Confianza** y **Lift**.

---

## 4. Notas y Avances de la Tesis
*(Esta sección se irá expandiendo a medida que ejecutemos las fases del modelado y la evaluación del proyecto).*
