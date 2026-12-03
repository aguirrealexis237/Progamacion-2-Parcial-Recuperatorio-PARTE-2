# ===================================================
# funciones_p2.py - Lógica de procesamiento sobre listas de diccionarios
# ===================================================

def convertir_a_minusculas(cadena: str) -> str:
    """
    Convierte una cadena de caracteres a minúsculas aplicando algoritmia
    sobre los códigos ASCII, sin utilizar métodos de la clase str.

    Args:
        cadena (str): Cadena a convertir.

    Returns:
        str: Cadena resultante en minúsculas.
    """
    resultado = ""
    for i in range(len(cadena)):
        char = cadena[i]
        if 'A' <= char <= 'Z':
            resultado += chr(ord(char) + 32)
        else:
            resultado += char
    return resultado


def existe_alumno_por_legajo(alumnos: list, legajo: int) -> bool:
    """
    Verifica si un alumno con el legajo indicado ya se encuentra en la lista.

    Args:
        alumnos (list): Lista de diccionarios de alumnos.
        legajo (int): Legajo a buscar.

    Returns:
        bool: True si el legajo ya existe, False en caso contrario.
    """
    for i in range(len(alumnos)):
        if alumnos[i]["legajo"] == legajo:
            return True
    return False


def acumular_alumnos_sin_duplicados(lista_destino: list, lista_origen: list) -> int:
    """
    Agrega a la lista destino únicamente los alumnos de la lista origen
    cuyo legajo no exista previamente en la lista destino.

    Args:
        lista_destino (list): Lista acumuladora actual.
        lista_origen (list): Nuevos alumnos a incorporar.

    Returns:
        int: Cantidad de nuevos alumnos efectivamente agregados.
    """
    agregados = 0
    for i in range(len(lista_origen)):
        alumno = lista_origen[i]
        if not existe_alumno_por_legajo(lista_destino, alumno["legajo"]):
            lista_destino.append(alumno)
            agregados += 1
    return agregados


def filtrar_alumnos_por_campo_igual(alumnos: list, clave: str, valor: int) -> list:
    """
    Filtra una lista de alumnos obteniendo aquellos cuya clave coincida con un valor entero.

    Args:
        alumnos (list): Lista de diccionarios de alumnos.
        clave (str): Nombre de la clave a evaluar (ej. 'plan').
        valor (int): Valor esperado.

    Returns:
        list: Lista con los alumnos coincidentes.
    """
    filtrados = []
    for i in range(len(alumnos)):
        if alumnos[i][clave] == valor:
            filtrados.append(alumnos[i])
    return filtrados


def filtrar_alumnos_por_campo_comparacion(alumnos: list, clave: str, valor_limite: float, es_menor: bool) -> list:
    """
    Filtra alumnos comparando un campo numérico con un valor límite (menor o mayor estricto).

    Args:
        alumnos (list): Lista de diccionarios de alumnos.
        clave (str): Clave a comparar (ej. 'egreso', 'nota_promedio').
        valor_limite (float): Límite numérico.
        es_menor (bool): True si busca valores estrictamente menores, False si busca mayores.

    Returns:
        list: Lista con los alumnos filtrados.
    """
    filtrados = []
    for i in range(len(alumnos)):
        val = alumnos[i][clave]
        if es_menor and val < valor_limite:
            filtrados.append(alumnos[i])
        elif not es_menor and val > valor_limite:
            filtrados.append(alumnos[i])
    return filtrados


def calcular_promedio_notas(alumnos: list) -> float:
    """
    Calcula la nota promedio general de una lista de alumnos acumulando
    manualmente las notas en un bucle for sin utilizar la función sum().

    Args:
        alumnos (list): Lista de diccionarios de alumnos.

    Returns:
        float: Promedio de notas, o 0.0 si la lista está vacía.
    """
    cantidad = len(alumnos)
    if cantidad == 0:
        return 0.0

    suma_notas = 0.0
    for i in range(len(alumnos)):
        suma_notas += alumnos[i]["nota_promedio"]

    return suma_notas / cantidad


def ordenar_alumnos_por_apellido_asc(alumnos: list) -> list:
    """
    Ordena una copia de la lista de diccionarios alfabéticamente por apellido (A-Z)
    utilizando el algoritmo de Ordenamiento por Burbuja (Bubble Sort).
    Normaliza las cadenas a minúsculas mediante ASCII para evitar fallos por mayúsculas/minúsculas.

    Args:
        alumnos (list): Lista original de alumnos.

    Returns:
        list: Copia ordenada alfabéticamente de la lista.
    """
    lista_ordenada = []
    for i in range(len(alumnos)):
        lista_ordenada.append(alumnos[i])

    n = len(lista_ordenada)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            apellido_1 = convertir_a_minusculas(lista_ordenada[j]["apellido"])
            apellido_2 = convertir_a_minusculas(lista_ordenada[j + 1]["apellido"])

            if apellido_1 > apellido_2:
                aux = lista_ordenada[j]
                lista_ordenada[j] = lista_ordenada[j + 1]
                lista_ordenada[j + 1] = aux

    return lista_ordenada
