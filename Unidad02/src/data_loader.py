"""
data_loader.py — Carga y validación del dataset de riesgo crediticio Banco Wiesse.
"""
import logging
import pandas as pd
from pathlib import Path

logger = logging.getLogger(__name__)

COLUMNAS_REQUERIDAS = {
    'Edad', 'Flag_hipertension',	#'Genero', 
    'Flag_problem_cardiaco',		#'Estados_civil', 'Tipo_trabajo',
    'Promedio_nivel_glucosa',		#'Zona_residencia', 
    'IMC', #'Flag_fumador',
    'Default',      #Ataque_cardiaco cambio por  Default
}

def cargar_datos(ruta: str) -> pd.DataFrame:
    """
    Carga el CSV de Problema Caridaco

    Args:
        ruta: Ruta al archivo CSV (sep=';', decimal='.').
    Returns:
        DataFrame crudo con los datos originales.
    Raises:
        FileNotFoundError: Si el archivo no existe.
        ValueError: Si faltan columnas requeridas.
    """
    path = Path(ruta)
    if not path.exists():
        raise FileNotFoundError(f'Archivo no encontrado: {ruta}')
    logger.info('Cargando datos desde %s', ruta)
    df = pd.read_csv(path, sep=';', decimal='.')
    faltantes = COLUMNAS_REQUERIDAS - set(df.columns)
    if faltantes:
        raise ValueError(f'Columnas faltantes en el dataset: {faltantes}')
    logger.info('Dataset cargado: %d filas x %d columnas', *df.shape)
    logger.info('Distribucion Default: %s', df['Default'].value_counts().to_dict())
    return df