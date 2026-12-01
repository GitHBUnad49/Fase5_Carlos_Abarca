"""Protección del banco de baterías de 24 V con sensor INA219 (Tarea 2).

Versión integrada: el ciclo de muestreo vive dentro de una función, de
modo que importar el módulo no ejecuta la simulación.
"""

from configuracion import (
    MAX_CICLOS_MUESTREO,
    PASO_DISIPACION_V,
    PASO_FLOTACION_V,
    PASO_RECARGA_V,
    VOLTAJE_DESCARGA_V,
    VOLTAJE_FLOTACION_MAX_V,
    VOLTAJE_FUSIBLE_V,
    VOLTAJE_NOMINAL_V,
)

FUSIBLE_ABIERTO = "fusible_abierto"
CORTE_BAJA = "corte_baja"
FLOTACION = "flotacion"
BANCO_SATURADO = "banco_saturado"

MENSAJES_ESTADO = {
    FUSIBLE_ABIERTO: "Sobretensión extrema. Fusible abierto.",
    CORTE_BAJA: "Desconexión de carga por descarga.",
    FLOTACION: "Sistema operativo en flotación.",
    BANCO_SATURADO: "Disipador térmico activado.",
}

ETIQUETAS_ESTADO = {
    FUSIBLE_ABIERTO: "[PELIGRO]",
    CORTE_BAJA: "[ALERTA]",
    FLOTACION: "[OK]",
    BANCO_SATURADO: "[ALERTA]",
}

AJUSTE_POR_ESTADO_V = {
    CORTE_BAJA: PASO_RECARGA_V,
    FLOTACION: PASO_FLOTACION_V,
    BANCO_SATURADO: -PASO_DISIPACION_V,
}


def clasificar_voltaje(voltaje_v):
    """Devuelve el estado de protección para una lectura del INA219."""
    if voltaje_v > VOLTAJE_FUSIBLE_V:
        return FUSIBLE_ABIERTO
    if voltaje_v < VOLTAJE_DESCARGA_V:
        return CORTE_BAJA
    if voltaje_v <= VOLTAJE_FLOTACION_MAX_V:
        return FLOTACION
    return BANCO_SATURADO


def simular_banco_baterias(voltaje_inicial_v=VOLTAJE_NOMINAL_V,
                           max_ciclos=MAX_CICLOS_MUESTREO,
                           imprimir=True):
    """Simula el muestreo del banco y devuelve el historial de estados.

    Cada elemento del historial es (ciclo, voltaje_v, estado). El ciclo
    se detiene al abrir el fusible o al llegar a max_ciclos.
    """
    historial = []
    voltaje_v = voltaje_inicial_v
    for ciclo in range(1, max_ciclos + 1):
        estado = clasificar_voltaje(voltaje_v)
        historial.append((ciclo, round(voltaje_v, 2), estado))
        if imprimir:
            print(f"Ciclo {ciclo:02d} | {voltaje_v:5.1f} V -> "
                  f"{ETIQUETAS_ESTADO[estado]} {MENSAJES_ESTADO[estado]}")
        if estado == FUSIBLE_ABIERTO:
            break
        voltaje_v += AJUSTE_POR_ESTADO_V[estado]
    return historial


if __name__ == "__main__":
    simular_banco_baterias()
