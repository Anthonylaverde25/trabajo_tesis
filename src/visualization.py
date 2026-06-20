\"\"\"
Módulo de Visualización - Proyecto PASCAL
-----------------------------------------
Este módulo define la configuración visual estándar del proyecto y funciones
para generar gráficos de alta calidad (300 DPI) para la tesis.
\"\"\"

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

def set_thesis_style():
    \"\"\"
    Establece la configuración de estilo para los gráficos de Matplotlib y Seaborn
    siguiendo estándares académicos y estéticos profesionales.
    \"\"\"
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({
        'font.size': 11,
        'axes.labelsize': 12,
        'axes.titlesize': 14,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'figure.titlesize': 16,
        'figure.dpi': 100,
        'savefig.dpi': 300,  # Resolución para impresión académica
        'savefig.bbox': 'tight'
    })
    # Definir paleta de colores coherente y elegante (azul marino, naranja apagado, verde oliva, rojo ladrillo)
    sns.set_palette("muted")
    print("Estilo visual académico configurado (Guardado a 300 DPI por defecto).")

def save_plot(fig, filename: str, directory: str = "reports/figures") -> str:
    \"\"\"
    Guarda el gráfico en la ruta especificada asegurando que la carpeta exista.
    
    Parámetros:
    -----------
    fig : matplotlib.figure.Figure
        La figura a guardar.
    filename : str
        Nombre del archivo (ej. 'rfm_distribuciones.png').
    directory : str, opcional (por defecto 'reports/figures')
        Carpeta destino dentro del proyecto.
        
    Retorna:
    --------
    str
        Ruta absoluta o relativa donde se guardó la figura.
    \"\"\"
    os.makedirs(directory, exist_ok=True)
    filepath = os.path.join(directory, filename)
    fig.savefig(filepath)
    print(f"Gráfico guardado en: {filepath}")
    return filepath

def plot_rfm_distributions(rfm: pd.DataFrame, filename: str = "rfm_distributions.png"):
    \"\"\"
    Genera histogramas con curvas KDE para visualizar la distribución de Recencia,
    Frecuencia y Valor Monetario de los clientes.
    \"\"\"
    set_thesis_style()
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    metrics = ['Recency', 'Frequency', 'Monetary']
    titles = ['Distribución de Recencia (Días)', 'Distribución de Frecuencia (Compras)', 'Distribución de Valor Monetario (£)']
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    
    for i, metric in enumerate(metrics):
        sns.histplot(rfm[metric], kde=True, ax=axes[i], color=colors[i], bins=30)
        axes[i].set_title(titles[i])
        axes[i].set_xlabel(metric)
        axes[i].set_ylabel("Densidad / Frecuencia")
        
    plt.tight_layout()
    save_plot(fig, filename)
    plt.close(fig)
