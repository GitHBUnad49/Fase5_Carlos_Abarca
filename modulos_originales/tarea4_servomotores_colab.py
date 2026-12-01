"""Escenario 5: posicionamiento de servomotores de un brazo robótico.

Versión refactorizada según PEP 8. Convierte los ángulos de los ejes a
enteros sin pasar por texto y valida el rango mecánico del servomotor.
"""

ANGULO_MIN_GRADOS = 0.0
ANGULO_MAX_GRADOS = 180.0


def procesar_coordenadas_servo_opt(angulos_grados):
    """Convierte ángulos en grados (float) a enteros truncados.

    int() trunca hacia cero igual que la versión original, pero opera
    directamente sobre el flotante, sin crear cadenas ni listas temporales.
    """
    return list(map(int, angulos_grados))


def verificar_limites_servo(angulos_grados):
    """Devuelve las lecturas que salen del rango mecánico del servomotor.

    Se valida el ángulo flotante (antes de truncar) para no ocultar
    sobrerrecorridos como 180.4 grados, que truncado parecería 180.
    """
    if not angulos_grados:
        return []
    if (min(angulos_grados) >= ANGULO_MIN_GRADOS
            and max(angulos_grados) <= ANGULO_MAX_GRADOS):
        return []
    return [
        (indice, angulo)
        for indice, angulo in enumerate(angulos_grados)
        if not ANGULO_MIN_GRADOS <= angulo <= ANGULO_MAX_GRADOS
    ]


def ciclo_muestreo_servo(angulos_grados):
    """Ejecuta un ciclo de muestreo: valida el rango y convierte."""
    fallas = verificar_limites_servo(angulos_grados)
    return procesar_coordenadas_servo_opt(angulos_grados), fallas


def reportar_estado_servo(angulos_grados):
    """Imprime la alerta técnica según las restricciones del hardware."""
    angulos_enteros, fallas = ciclo_muestreo_servo(angulos_grados)
    if fallas:
        print(f"ALERTA: {len(fallas)} lectura(s) fuera del rango "
              f"{ANGULO_MIN_GRADOS:.0f}° a {ANGULO_MAX_GRADOS:.0f}°: "
              f"{fallas[:5]}")
    else:
        print("Ejes dentro del rango seguro del servomotor (0° a 180°).")
    return angulos_enteros


angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000
