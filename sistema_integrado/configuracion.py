"""Parámetros del nodo solar UNAD, reunidos en un solo lugar.

El operario puede ajustar aquí los umbrales sin tocar la lógica de los
módulos. Cada nombre indica la magnitud y su unidad al final.
"""

# Banco de baterías de 24 V con sensor INA219 (Tarea 2).
VOLTAJE_NOMINAL_V = 24.0
VOLTAJE_DESCARGA_V = 21.0  # Por debajo se desconecta la carga.
VOLTAJE_FLOTACION_MAX_V = 27.5  # Hasta aquí opera en flotación.
VOLTAJE_FUSIBLE_V = 30.0  # Por encima se abre el fusible.
PASO_RECARGA_V = 1.0
PASO_FLOTACION_V = 0.2
PASO_DISIPACION_V = 1.5
MAX_CICLOS_MUESTREO = 20

# Controlador de carga Phocos MPPT (Tarea 3).
MAX_INTENTOS_CONSULTA = 3

# Servomotores del brazo robótico (Tarea 4).
ANGULO_MIN_GRADOS = 0.0
ANGULO_MAX_GRADOS = 180.0
