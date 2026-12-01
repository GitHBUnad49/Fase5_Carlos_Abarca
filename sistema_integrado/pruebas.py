"""Pruebas automáticas del sistema integrado del nodo solar.

Se ejecutan con: python pruebas.py
No requieren bibliotecas externas ni teclado.
"""

import contextlib
import io

from control_baterias import (
    BANCO_SATURADO,
    CORTE_BAJA,
    FLOTACION,
    FUSIBLE_ABIERTO,
    clasificar_voltaje,
    simular_banco_baterias,
)
from medicion_cpu import procesar_coordenadas_servo_original
from nodo_solar import operar_brazo, revisar_controlador_mppt
from registros_mppt import (
    consultar_registros,
    normalizar_direccion,
    resolver_consulta,
    verificar_lectura,
)
from servomotores import convertir_angulos_servo, verificar_limites_servo


def simular_logica_original(voltaje_v=24.0, max_ciclos=20):
    """Repite la lógica de la Tarea 2 tal como se entregó."""
    voltajes = []
    chequeo_baterias = True
    ciclo = 0
    while chequeo_baterias and ciclo < max_ciclos:
        ciclo += 1
        voltajes.append(round(voltaje_v, 2))
        if voltaje_v > 30:
            chequeo_baterias = False
        elif voltaje_v < 21:
            voltaje_v += 1.0
        elif voltaje_v >= 21 and voltaje_v <= 27.5:
            voltaje_v += 0.2
        else:
            voltaje_v -= 1.5
    return voltajes


def prueba_umbrales_bateria():
    assert clasificar_voltaje(30.1) == FUSIBLE_ABIERTO
    assert clasificar_voltaje(20.9) == CORTE_BAJA
    assert clasificar_voltaje(21.0) == FLOTACION
    assert clasificar_voltaje(27.5) == FLOTACION
    assert clasificar_voltaje(27.6) == BANCO_SATURADO


def prueba_simulacion_igual_a_tarea2():
    for inicial_v in (24.0, 18.0, 31.0):
        historial = simular_banco_baterias(inicial_v, imprimir=False)
        voltajes = [voltaje_v for _, voltaje_v, _ in historial]
        assert voltajes == simular_logica_original(inicial_v)


def prueba_formatos_de_direccion():
    assert normalizar_direccion("10") == "0x10"
    assert normalizar_direccion("0X15") == "0x15"
    assert normalizar_direccion("0x010") == "0x10"
    assert normalizar_direccion("zz") is None


def prueba_consulta_por_origen():
    assert resolver_consulta(" battery ") == "0x11"
    assert resolver_consulta("0x99") is None
    assert resolver_consulta("") is None


def prueba_limite_de_intentos():
    respuestas = iter(["abc", "11"])
    with contextlib.redirect_stdout(io.StringIO()):
        encontrada = consultar_registros(lambda _: next(respuestas))
        fallidas = iter(["x", "y", "z", "no_debe_leerse"])
        no_encontrada = consultar_registros(lambda _: next(fallidas))
    assert encontrada == "0x11"
    assert no_encontrada is None
    assert next(fallidas) == "no_debe_leerse"


def prueba_lecturas_mppt():
    assert verificar_lectura("0x10", 150.0)
    assert not verificar_lectura("0x10", 150.1)
    with contextlib.redirect_stdout(io.StringIO()):
        assert not revisar_controlador_mppt({"0x11": 61.0})


def prueba_servo_igual_al_original():
    angulos = [45.5, 90.2, 12.3, 179.9, 0.9, 179.99] * 10
    assert (convertir_angulos_servo(angulos)
            == procesar_coordenadas_servo_original(angulos))


def prueba_alertas_servo():
    fallas = verificar_limites_servo([45.5, 185.3, 90.2, -3.7, 180.4])
    assert fallas == [(1, 185.3), (3, -3.7), (4, 180.4)]
    assert verificar_limites_servo([0.0, 180.0]) == []


def prueba_brazo_sin_energia():
    with contextlib.redirect_stdout(io.StringIO()):
        assert operar_brazo(FUSIBLE_ABIERTO, [90.0]) is None
        assert operar_brazo(CORTE_BAJA, [90.0]) is None
        assert operar_brazo(FLOTACION, [90.5]) == [90]


PRUEBAS = [
    prueba_umbrales_bateria,
    prueba_simulacion_igual_a_tarea2,
    prueba_formatos_de_direccion,
    prueba_consulta_por_origen,
    prueba_limite_de_intentos,
    prueba_lecturas_mppt,
    prueba_servo_igual_al_original,
    prueba_alertas_servo,
    prueba_brazo_sin_energia,
]


if __name__ == "__main__":
    for prueba in PRUEBAS:
        prueba()
        print(f"[OK] {prueba.__name__}")
    print(f"{len(PRUEBAS)} pruebas superadas.")
