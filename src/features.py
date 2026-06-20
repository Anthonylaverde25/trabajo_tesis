\"\"\"
Módulo de Ingeniería de Características - Proyecto PASCAL
---------------------------------------------------------
Este módulo contiene las funciones para transformar las transacciones crudas en
características analíticas a nivel de cliente, principalmente el modelo RFM.
\"\"\"

import pandas as pd
import numpy as np

def calculate_rfm(df: pd.DataFrame, reference_date: pd.Timestamp = None) -> pd.DataFrame:
    \"\"\"
    Calcula las métricas RFM (Recency, Frequency, Monetary) por cliente.
    
    Definiciones de las variables en el contexto del negocio:
    - **Recency (R) - Recencia**: Días transcurridos desde la última compra del cliente
      hasta la fecha de referencia del análisis. Un menor valor indica mayor actividad reciente.
    - **Frequency (F) - Frecuencia**: Número total de compras únicas (números de factura
      diferentes) realizadas por el cliente en el periodo evaluado.
    - **Monetary (M) - Valor Monetario**: Monto total gastado por el cliente en el periodo.
      Calculado como la sumatoria de (Quantity * Price) para todas sus transacciones.
      
    Parámetros:
    -----------
    df : pd.DataFrame
        DataFrame de transacciones limpias (debe contener 'Customer ID', 'InvoiceDate',
        'Invoice', 'Quantity', y 'Price').
    reference_date : pd.Timestamp, opcional
        Fecha base para el cálculo de la recencia. Si es None, se usará el día siguiente
        de la última transacción registrada en el dataset.
        
    Retorna:
    --------
    pd.DataFrame
        DataFrame con índice 'Customer ID' y columnas ['Recency', 'Frequency', 'Monetary'].
    \"\"\"
    # Validar columnas requeridas
    required_cols = ['Customer ID', 'InvoiceDate', 'Invoice', 'Quantity', 'Price']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Falta la columna requerida '{col}' en el DataFrame.")
            
    # Calcular el monto total por fila
    df_rfm = df.copy()
    df_rfm['TotalAmount'] = df_rfm['Quantity'] * df_rfm['Price']
    
    # Determinar la fecha de referencia
    if reference_date is None:
        reference_date = df_rfm['InvoiceDate'].max() + pd.Timedelta(days=1)
        
    print(f"Fecha de referencia utilizada para Recency: {reference_date}")
    
    # Agrupación por cliente
    rfm = df_rfm.groupby('Customer ID').agg({
        'InvoiceDate': lambda x: (reference_date - x.max()).days,
        'Invoice': 'nunique',
        'TotalAmount': 'sum'
    })
    
    # Renombrar columnas
    rfm.rename(columns={
        'InvoiceDate': 'Recency',
        'Invoice': 'Frequency',
        'TotalAmount': 'Monetary'
    }, inplace=True)
    
    print(f"Métricas RFM calculadas para {len(rfm)} clientes únicos.")
    
    return rfm
