\"\"\"
Módulo de Carga y Limpieza de Datos - Proyecto PASCAL
-----------------------------------------------------
Este archivo contiene las funciones necesarias para cargar y limpiar los datos del
dataset online_retail_II.xlsx de forma consistente.
\"\"\"

import pandas as pd
import numpy as np

def load_raw_data(filepath: str, sheet_name: str = "Year 2009-2010") -> pd.DataFrame:
    \"\"\"
    Carga el dataset de transacciones desde una pestaña específica del archivo Excel.
    
    Parámetros:
    -----------
    filepath : str
        Ruta al archivo Excel (.xlsx).
    sheet_name : str, opcional (por defecto "Year 2009-2010")
        Nombre de la pestaña del Excel a cargar ('Year 2009-2010' o 'Year 2010-2011').
        
    Retorna:
    --------
    pd.DataFrame
        DataFrame de Pandas con los datos cargados.
    \"\"\"
    try:
        df = pd.read_excel(filepath, sheet_name=sheet_name)
        print(f"Cargados exitosamente {len(df)} registros desde la pestaña '{sheet_name}'.")
        return df
    except Exception as e:
        print(f"Error al cargar el archivo {filepath} pestaña '{sheet_name}': {e}")
        raise e

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    \"\"\"
    Realiza la limpieza inicial de los datos cargados de acuerdo a la metodología CRISP-DM.
    
    Pasos incluidos:
    1. Conversión de tipos de datos.
    2. Identificación y descarte de registros nulos en 'Customer ID'.
    3. Identificación y descarte de registros duplicados.
    4. Separación de transacciones normales y transacciones canceladas (Invoice empieza con 'C').
    5. Filtrado de registros con cantidades o precios <= 0.
    
    Parámetros:
    -----------
    df : pd.DataFrame
        DataFrame original de transacciones.
        
    Retorna:
    --------
    pd.DataFrame
        DataFrame limpio de transacciones válidas.
    \"\"\"
    df_clean = df.copy()
    
    # 1. Eliminar filas con Customer ID nulo (crucial para segmentación de clientes)
    df_clean = df_clean.dropna(subset=['Customer ID'])
    # Asegurar tipo entero para Customer ID (se lee como float por los nulos)
    df_clean['Customer ID'] = df_clean['Customer ID'].astype(int)
    
    # 2. Eliminar duplicados exactos
    initial_rows = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    duplicated_rows = initial_rows - len(df_clean)
    if duplicated_rows > 0:
        print(f"Se eliminaron {duplicated_rows} filas duplicadas.")
        
    # 3. Separar cancelaciones (Invoice que empieza por 'C' o es de tipo string conteniendo 'C')
    # Nota: Invoice puede venir como entero en transacciones válidas, lo convertimos a string para verificar
    df_clean['Invoice'] = df_clean['Invoice'].astype(str).str.strip()
    is_cancelled = df_clean['Invoice'].str.startswith('C')
    
    df_normal = df_clean[~is_cancelled].copy()
    df_cancelled = df_clean[is_cancelled].copy()
    
    print(f"Transacciones válidas: {len(df_normal)} | Cancelaciones identificadas: {len(df_cancelled)}")
    
    # 4. Filtrar precios y cantidades negativas/cero en transacciones normales
    # (Ya que las cancelaciones tienen cantidades negativas por naturaleza)
    df_normal = df_normal[(df_normal['Quantity'] > 0) & (df_normal['Price'] > 0)]
    
    return df_normal
