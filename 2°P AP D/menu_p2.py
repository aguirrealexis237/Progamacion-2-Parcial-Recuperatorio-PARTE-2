# ===================================================
# menu_p2.py - Flujo de control e integración de módulos
# ===================================================

from constantes_p2 import (
    RUTA_JSON_DEFECTO,
    ANIO_EGRESO_HISTORICO,
    NOTA_SALON_FAMA
)
from entradas_p2 import (
    pedir_plan_validado,
    pedir_opcion_menu,
    pedir_modo_carga
)
from archivos_p2 import cargar_alumnos_desde_json
from funciones_p2 import (
    acumular_alumnos_sin_duplicados,
    filtrar_alumnos_por_campo_igual,
    filtrar_alumnos_por_campo_comparacion,
    calcular_promedio_notas,
    ordenar_alumnos_por_apellido_asc
)
from salidas_p2 import (
    mostrar_mensaje,
    mostrar_error,
    mostrar_menu_principal,
    mostrar_submenu_memoria,
    mostrar_lista_egresados,
    mostrar_resumen_promedio,
    pausar
)


def procesar_opcion_carga(lista_alumnos: list) -> list:
    """
    Gestiona la lectura de datos desde el archivo JSON y la interacción
    para el manejo de memoria (sobrescribir o agregar sin duplicar legajos).

    Args:
        lista_alumnos (list): Lista actual de alumnos en memoria.

    Returns:
        list: Lista actualizada de alumnos en memoria.
    """
    nuevos_alumnos = cargar_alumnos_desde_json(RUTA_JSON_DEFECTO)
    if len(nuevos_alumnos) == 0:
        mostrar_error(f"No se pudo cargar el archivo '{RUTA_JSON_DEFECTO}' o el archivo no existe/está vacío.")
        return lista_alumnos

    if len(lista_alumnos) > 0:
        mostrar_submenu_memoria()
        modo = pedir_modo_carga()
        if modo == 'A':
            lista_alumnos = nuevos_alumnos
            mostrar_mensaje(f"[OK] Lista sobreescrita con éxito. Total: {len(lista_alumnos)} alumnos.")
        else:
            agregados = acumular_alumnos_sin_duplicados(lista_alumnos, nuevos_alumnos)
            mostrar_mensaje(f"[OK] Se agregaron {agregados} alumnos no duplicados. Total en lista: {len(lista_alumnos)}.")
    else:
        lista_alumnos = nuevos_alumnos
        mostrar_mensaje(f"[OK] Se leyeron {len(lista_alumnos)} alumnos exitosamente desde '{RUTA_JSON_DEFECTO}'.")

    return lista_alumnos


def ejecutar_menu_p2() -> None:
    """
    Controla el menú interactivo para la Parte 2 delegando las entradas,
    los procesos algorítmicos y las impresiones de salida a sus respectivos módulos.
    """
    lista_alumnos = []
    opcion = ""

    while opcion != "6":
        mostrar_menu_principal()
        opcion = pedir_opcion_menu(1, 6)

        if opcion == "1":
            lista_alumnos = procesar_opcion_carga(lista_alumnos)
            pausar()

        elif opcion in ("2", "3", "4", "5"):
            if len(lista_alumnos) == 0:
                mostrar_error("Debe realizar la carga de alumnos (Opción 1) antes de consultar estadísticas.")
            else:
                if opcion == "2":
                    plan = pedir_plan_validado()
                    filtrados = filtrar_alumnos_por_campo_igual(lista_alumnos, "plan", plan)
                    mostrar_lista_egresados(filtrados, f"Egresados Plan {plan}")

                elif opcion == "3":
                    anteriores = filtrar_alumnos_por_campo_comparacion(
                        lista_alumnos, "egreso", ANIO_EGRESO_HISTORICO, es_menor=True
                    )
                    prom_gen = calcular_promedio_notas(anteriores)
                    mostrar_resumen_promedio(
                        anteriores, prom_gen, f"Egresados Anteriores al Año {ANIO_EGRESO_HISTORICO}"
                    )

                elif opcion == "4":
                    destacados = filtrar_alumnos_por_campo_comparacion(
                        lista_alumnos, "nota_promedio", NOTA_SALON_FAMA, es_menor=False
                    )
                    prom_gen = calcular_promedio_notas(destacados)
                    mostrar_resumen_promedio(
                        destacados, prom_gen, f"Salón de la Fama (Promedio > {NOTA_SALON_FAMA})"
                    )

                elif opcion == "5":
                    lista_ordenada = ordenar_alumnos_por_apellido_asc(lista_alumnos)
                    mostrar_lista_egresados(lista_ordenada, "Egresados Ordenados por Apellido (A-Z)")

            pausar()

        elif opcion == "6":
            mostrar_mensaje("Saliendo del módulo de la Parte 2...")

        else:
            mostrar_error("Opción inválida. Intente de nuevo.")
            pausar()
