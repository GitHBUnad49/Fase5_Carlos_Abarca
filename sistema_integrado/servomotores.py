"""Posicionamiento de los servomotores del brazo robótico (Tarea 4).

Convierte los ángulos de los ejes a enteros sin pasar por texto y
valida el rango mecánico del servomotor antes de truncar.
"""

from configuracion import ANGULO_MAX_GRADOS, ANGULO_MIN_GRADOS


def convertir_angulos_servo(angulos_grados):
    """Convierte ángulos en grados (float) a enteros truncados.

    int() trunca hacia cero sobre el flotante, sin crear cadenas ni
    listas temporales; map() recorre la lista en código C.
    """
    return list(map(int, angulos_grados))


def verificar_limites_servo(angulos_grados):
    """Devuelve las lecturas que salen del rango mecánico del servomotor.

    Se valida el ángulo flotante para no ocultar sobrerrecorridos como
    180.4 grados, que al truncarse parecerían 180.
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


def ejecutar_ciclo_servo(angulos_grados):
    """Ejecuta un ciclo de muestreo: valida el rango y convierte."""
    fallas = verificar_limites_servo(angulos_grados)
    return convertir_angulos_servo(angulos_grados), fallas


def reportar_estado_servo(angulos_grados):
    """Imprime la alerta técnica según las restricciones del hardware."""
    angulos_enteros, fallas = ejecutar_ciclo_servo(angulos_grados)
    if fallas:
        print(f"[ALERTA] {len(fallas)} lectura(s) fuera del rango "
              f"{ANGULO_MIN_GRADOS:.0f}° a {ANGULO_MAX_GRADOS:.0f}°: "
              f"{fallas[:5]}")
    else:
        print("[OK] Ejes dentro del rango seguro del servomotor "
              f"({ANGULO_MIN_GRADOS:.0f}° a {ANGULO_MAX_GRADOS:.0f}°).")
    return angulos_enteros
