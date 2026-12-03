# ===================================================
# entradas_p2.py - Validaciones e ingresos de datos
# ===================================================

from constantes_p2 import PLANES_VALIDOS


def limpiar_caracteres_invisibles(cadena: str) -> str:
    """
    Elimina espacios, saltos de línea y tabulaciones de una cadena
    utilizando algoritmia propia sin métodos de la clase str.

    Args:
        cadena (str): Cadena original a limpiar.

    Returns:
        str: Cadena sin espacios ni caracteres invisibles.
    """
    cadena_limpia = ""
    for i in range(len(cadena)):
        char = cadena[i]
        if char != '\n' and char != '\r' and char != ' ' and char != '\t':
            cadena_limpia += char
    return cadena_limpia


def es_entero(cadena: str) -> bool:
    """
    Verifica si una cadena representa un número entero positivo
    recorriendo los caracteres y validando su rango ASCII ('0' a '9').

    Args:
        cadena (str): Cadena a verificar.

    Returns:
        bool: True si representa un número entero, False en caso contrario.
    """
    cadena = limpiar_caracteres_invisibles(cadena)
    if len(cadena) == 0:
        return False
    for i in range(len(cadena)):
        if cadena[i] < '0' or cadena[i] > '9':
            return False
    return True


def pedir_plan_validado() -> int:
    """
    Solicita un plan de estudio al usuario y valida mediante un bucle while
    que sea un valor numérico y pertenezca a PLANES_VALIDOS.

    Returns:
        int: Plan de estudio validado.
    """
    plan_str = input("Elija el plan a consultar (1991 / 2003 / 2024): ")
    while True:
        if es_entero(plan_str):
            val = int(plan_str)
            es_valido = False
            for p in PLANES_VALIDOS:
                if val == p:
                    es_valido = True
                    break
            if es_valido:
                return val
        print("Error: Plan no válido. Debe ingresar 1991, 2003 o 2024.")
        plan_str = input("Elija el plan a consultar (1991 / 2003 / 2024): ")


def pedir_opcion_menu(min_opc: int, max_opc: int) -> str:
    """
    Solicita y retorna una opción del menú limpiando caracteres invisibles.

    Args:
        min_opc (int): Opción mínima permitida.
        max_opc (int): Opción máxima permitida.

    Returns:
        str: Opción ingresada limpia.
    """
    opc = input(f"Ingrese una opción ({min_opc}-{max_opc}): ")
    return limpiar_caracteres_invisibles(opc)


def pedir_modo_carga() -> str:
    """
    Solicita el modo de carga (A para sobreescribir, B para acumular sin duplicados).

    Returns:
        str: 'A' o 'B'.
    """
    modo = input("Elija opción (A/B): ")
    modo_limpio = limpiar_caracteres_invisibles(modo)
    if len(modo_limpio) > 0:
        char = modo_limpio
        if char == 'a' or char == 'A':
            return 'A'
        if char == 'b' or char == 'B':
            return 'B'
    return 'A'
