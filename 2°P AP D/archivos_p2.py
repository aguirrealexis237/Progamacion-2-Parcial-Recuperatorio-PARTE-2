# ===================================================
# archivos_p2.py - Lectura y deserialización de archivos JSON
# ===================================================

import json
import os
from constantes_p2 import RUTA_JSON_DEFECTO


def cargar_alumnos_desde_json(ruta_archivo: str = RUTA_JSON_DEFECTO) -> list:
    """
    Deserializa y carga la lista de diccionarios desde el archivo JSON indicado.
    Verifica la existencia del archivo con os.path.exists sin utilizar try/except
    ni realizar impresiones directas (print).

    Args:
        ruta_archivo (str): Ruta del archivo JSON a leer.

    Returns:
        list: Lista de diccionarios con los alumnos cargados, o lista vacía si no existe.
    """
    if not os.path.exists(ruta_archivo):
        return []

    archivo = open(ruta_archivo, "r", encoding="utf-8")
    datos = json.load(archivo)
    archivo.close()
    return datos
