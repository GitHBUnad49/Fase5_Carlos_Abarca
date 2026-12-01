"""Programa principal del nodo solar UNAD con brazo robótico.

Integra los tres módulos desarrollados en el curso:
- registros_mppt: controlador de carga Phocos MPPT (Tarea 3).
- control_baterias: banco de baterías de 24 V con INA219 (Tarea 2).
- servomotores: posicionamiento del brazo robótico (Tarea 4).

Uso:
    python nodo_solar.py               Recorrido completo, sin teclado.
    python nodo_solar.py --voltaje 31  Recorrido con otro voltaje inicial.
    python nodo_solar.py --consulta    Consulta interactiva de registros.
"""

import argparse

from configuracion import VOLTAJE_NOMINAL_V
from control_baterias import (
    CORTE_BAJA,
    FUSIBLE_ABIERTO,
    MENSAJES_ESTADO,
    simular_banco_baterias,
)
from registros_mppt import REGISTROS_MPPT, consultar_registros
from registros_mppt import verificar_lectura
from servomotores import reportar_estado_servo

ANGULOS_DEMOSTRACION = [45.5, 90.2, 12.3, 179.9]
LECTURAS_MPPT_DEMOSTRACION = {"0x10": 96.4, "0x11": 32.5, "0x15": 12.0}
ESTADOS_SIN_ENERGIA = (CORTE_BAJA, FUSIBLE_ABIERTO)


def revisar_controlador_mppt(lecturas):
    """Compara cada lectura con el max_safe_value de su registro."""
    print("\n[1] Controlador de carga Phocos MPPT")
    todas_seguras = True
    for direccion, valor in lecturas.items():
        registro = REGISTROS_MPPT[direccion]
        segura = verificar_lectura(direccion, valor)
        todas_seguras = todas_seguras and segura
        etiqueta = "[OK]" if segura else "[ALERTA]"
        print(f"{etiqueta} {direccion} {registro['descripcion']}: "
              f"{valor} {registro['unidad']} (límite "
              f"{registro['max_safe_value']} {registro['unidad']})")
    return todas_seguras


def revisar_banco_baterias(voltaje_inicial_v):
    """Simula el banco de baterías y devuelve su último estado."""
    print("\n[2] Banco de baterías de 24 V (INA219)")
    historial = simular_banco_baterias(voltaje_inicial_v)
    return historial[-1][2]


def operar_brazo(estado_banco, angulos_grados):
    """Mueve el brazo solo si el banco puede alimentar la carga."""
    print("\n[3] Brazo robótico (servomotores)")
    if estado_banco in ESTADOS_SIN_ENERGIA:
        print("[ALERTA] Brazo detenido. Estado del banco: "
              f"{MENSAJES_ESTADO[estado_banco]}")
        return None
    angulos_enteros = reportar_estado_servo(angulos_grados)
    print("Posiciones enviadas a los servos:", angulos_enteros)
    return angulos_enteros


def main(argumentos=None):
    """Ejecuta el recorrido completo del nodo o la consulta interactiva."""
    analizador = argparse.ArgumentParser(
        description="Supervisión integrada del nodo solar UNAD.")
    analizador.add_argument("--consulta", action="store_true",
                            help="consulta interactiva de registros MPPT")
    analizador.add_argument("--voltaje", type=float,
                            default=VOLTAJE_NOMINAL_V,
                            help="voltaje inicial del banco en voltios")
    opciones = analizador.parse_args(argumentos)

    if opciones.consulta:
        consultar_registros()
        return

    print("NODO SOLAR UNAD - SUPERVISIÓN INTEGRADA")
    revisar_controlador_mppt(LECTURAS_MPPT_DEMOSTRACION)
    estado_banco = revisar_banco_baterias(opciones.voltaje)
    operar_brazo(estado_banco, ANGULOS_DEMOSTRACION)


if __name__ == "__main__":
    main()
