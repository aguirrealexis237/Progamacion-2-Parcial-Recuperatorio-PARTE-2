# ===================================================
# salidas_p2.py - Formateo e impresiones por pantalla
# ===================================================

def mostrar_mensaje(mensaje: str) -> None:
    """
    Imprime un mensaje general de confirmación o información por consola.

    Args:
        mensaje (str): Texto a mostrar.
    """
    print(f"\n{mensaje}")


def mostrar_error(mensaje: str) -> None:
    """
    Imprime un mensaje de advertencia o error por consola.

    Args:
        mensaje (str): Texto explicativo del error.
    """
    print(f"\n ERROR: {mensaje}")


def mostrar_menu_principal() -> None:
    """
    Imprime las opciones formateadas del menú principal de la Parte 2.
    """
    print("\n==========================================")
    print("  SISTEMA DE EGRESADOS (PARTE 2 - PROMOCIÓN)")
    print("==========================================")
    print("1. Cargar alumnos desde 'alumnos.json'")
    print("2. Mostrar egresados por plan (1991, 2003, 2024)")
    print("3. Mostrar egresados anteriores al año 2000")
    print("4. Salón de la Fama (Nota promedio > 9.0)")
    print("5. Mostrar alumnos ordenados por apellido (A-Z)")
    print("6. Salir")
    print("==========================================")


def mostrar_submenu_memoria() -> None:
    """
    Imprime las opciones del submenú de carga cuando ya existen alumnos en memoria.
    """
    print("\nYa existen alumnos en memoria:")
    print("  A. Sobreescribir la lista con los datos del archivo")
    print("  B. Mantener y agregar únicamente alumnos no duplicados")


def mostrar_alumno_formateado(alumno: dict) -> None:
    """
    Imprime los atributos de un diccionario de alumno formateados uniformemente.

    Args:
        alumno (dict): Diccionario con las claves de un egresado.
    """
    print(f"  • Legajo: {alumno['legajo']} | {alumno['apellido']}, {alumno['nombre']} | Plan: {alumno['plan']} | Egreso: {alumno['egreso']} | Promedio: {alumno['nota_promedio']:.2f}")


def mostrar_lista_egresados(alumnos: list, titulo: str) -> None:
    """
    Muestra la lista de egresados. Si la lista está vacía, informa adecuadamente.

    Args:
        alumnos (list): Lista de diccionarios a mostrar.
        titulo (str): Encabezado de la sección.
    """
    print(f"\n--- {titulo} ---")
    if len(alumnos) == 0:
        print("  No se encontraron egresados que cumplan con la condición.")
    else:
        for i in range(len(alumnos)):
            mostrar_alumno_formateado(alumnos[i])


def mostrar_resumen_promedio(alumnos: list, promedio_general: float, titulo: str) -> None:
    """
    Muestra la lista de egresados y la nota promedio general calculada para el grupo.

    Args:
        alumnos (list): Lista de diccionarios a mostrar.
        promedio_general (float): Nota promedio del grupo.
        titulo (str): Encabezado de la sección.
    """
    mostrar_lista_egresados(alumnos, titulo)
    if len(alumnos) > 0:
        print(f"  NOTA PROMEDIO GENERAL DEL GRUPO: {promedio_general:.2f}")


def pausar() -> None:
    """
    Realiza una pausa en la ejecución del menú esperando ENTER.
    """
    input("\nPresione ENTER para continuar...")
