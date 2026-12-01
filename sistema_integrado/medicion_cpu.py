"""Repite la medición de CPU de la Tarea 4 fuera de Google Colab.

Usa los mismos parámetros que %timeit -n 100 -r 7: siete rondas de cien
ejecuciones. Los tiempos dependen del equipo en que se ejecute.
"""

import statistics
import timeit

from servomotores import convertir_angulos_servo, ejecutar_ciclo_servo

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000
EJECUCIONES = 100
RONDAS = 7


def procesar_coordenadas_servo_original(angulos_grados):
    """Método original de la Tarea 4: float -> str -> int por lectura.

    Se reescribe con un argumento para poder medirlo con la misma lista.
    """
    angulos_enteros = []
    for angulo in angulos_grados:
        cadena_texto = str(angulo)
        parte_entera = cadena_texto.split(".")[0]
        valor_final = int(parte_entera)
        angulos_enteros.append(valor_final)
    return angulos_enteros


def medir_ms(funcion):
    """Devuelve la media y la desviación estándar en ms por ejecución."""
    tiempos = timeit.repeat(lambda: funcion(ANGULOS_EJE_ROBOT),
                            number=EJECUCIONES, repeat=RONDAS)
    por_ejecucion = [tiempo / EJECUCIONES * 1000 for tiempo in tiempos]
    return statistics.mean(por_ejecucion), statistics.stdev(por_ejecucion)


def main():
    """Mide las tres versiones e imprime la comparación."""
    versiones = {
        "Original (Tarea 4)": procesar_coordenadas_servo_original,
        "Optimizado": convertir_angulos_servo,
        "Optimizado + validación": ejecutar_ciclo_servo,
    }
    medias = {}
    print(f"{len(ANGULOS_EJE_ROBOT)} lecturas, {RONDAS} rondas de "
          f"{EJECUCIONES} ejecuciones")
    for nombre, funcion in versiones.items():
        media, desviacion = medir_ms(funcion)
        medias[nombre] = media
        print(f"{nombre:<25} {media:8.3f} ms ± {desviacion:.3f} ms")
    original = medias["Original (Tarea 4)"]
    optimizado = medias["Optimizado"]
    print(f"Reducción del tiempo: {(1 - optimizado / original) * 100:.2f} %")
    print(f"Aceleración: {original / optimizado:.1f} veces")


if __name__ == "__main__":
    main()
