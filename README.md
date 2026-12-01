# Nodo solar UNAD con brazo robótico

Proyecto integrado de la **Tarea 5 – Proyecto en GitHub y Artículo de
Sustentación** del curso **Lenguajes Interpretados (202037696)** de la
Universidad Nacional Abierta y a Distancia (UNAD), ECBTI.

- **Estudiante:** Carlos Andrés Abarca Caicedo (desarrollo individual)
- **Grupo:** 202037696_10
- **Tutor:** Luis Fernando Salas Núñez
- **Roles asumidos:** Líder de Integración, Auditor PEP 8, Redactor
  Técnico y Revisor de Calidad

## Reto industrial

Un nodo de energía solar alimenta una celda robotizada. El arreglo
fotovoltaico carga un banco de baterías de 24 V a través de un
controlador Phocos MPPT, y el banco alimenta un brazo robótico con
servomotores, que es la carga no prioritaria. El sistema integra los
tres módulos desarrollados durante el periodo:

| Módulo | Origen | Función |
| --- | --- | --- |
| `registros_mppt.py` | Tarea 3 | Mapa de registros del controlador Phocos MPPT (0x10, 0x11, 0x15) |
| `control_baterias.py` | Tarea 2 | Protección del banco de 24 V con sensor INA219 |
| `servomotores.py` | Tarea 4 | Conversión optimizada de ángulos y alertas de rango 0° a 180° |
| `configuracion.py` | Integración | Todos los umbrales con su unidad, editables en un solo lugar |
| `nodo_solar.py` | Integración | Programa principal que une los tres módulos |
| `pruebas.py` | Integración | 9 pruebas automáticas del sistema |
| `medicion_cpu.py` | Integración | Repite la medición de CPU de la Tarea 4 |

Si el banco de baterías queda en `corte_baja` o `fusible_abierto`, el
programa detiene el brazo robótico.

## Estructura

```
modulos_originales/   Código tal como se entregó en las Tareas 2, 3 y 4
sistema_integrado/    Sistema único normalizado bajo PEP 8
notebooks/            Cuaderno de Google Colab de la Tarea 4
```

## Ejecución

Requiere Python 3.12 o superior, sin bibliotecas externas.

```
cd sistema_integrado
python nodo_solar.py               # recorrido completo, sin teclado
python nodo_solar.py --voltaje 31  # prueba con otro voltaje inicial
python nodo_solar.py --consulta    # consulta de registros MPPT
python pruebas.py                  # pruebas automáticas
python medicion_cpu.py             # medición de tiempo de CPU
```

En la consulta se acepta la dirección en varios formatos (`0x11`, `11`,
`0X11`) o el origen del registro (`BATTERY`), sin importar mayúsculas.
Cada mensaje empieza con una etiqueta de texto (`[OK]`, `[ALERTA]`,
`[PELIGRO]`) e incluye la unidad de medida.

## Convenciones PEP 8 del sistema

- Indentación de 4 espacios y líneas de máximo 79 caracteres.
- Funciones y variables en `snake_case`, con verbo al inicio en las
  funciones (`clasificar_voltaje`, `convertir_angulos_servo`).
- Constantes en mayúsculas con la unidad al final (`VOLTAJE_FUSIBLE_V`,
  `ANGULO_MAX_GRADOS`).
- Ningún módulo ejecuta código al importarse: todo queda dentro de
  funciones y de `if __name__ == "__main__":`.
- Verificación con `pycodestyle`: 0 faltas en `sistema_integrado/`.

## Rendimiento de CPU (Tarea 4, Google Colab)

Medición con `%timeit -n 100 -r 7` sobre 16 000 lecturas de ángulos.

| Versión | Tiempo por ejecución |
| --- | --- |
| Original (float → str → int) | 11,296 ms ± 2,55 ms |
| Optimizada (`int()` con `map()`) | 0,392 ms ± 12,2 µs |
| Optimizada + validación de rango | 0,982 ms ± 247 µs |

Reducción del 96,53 % (28,8 veces más rápido) con resultado idéntico al
original. Cuaderno de Colab:
https://colab.research.google.com/drive/1Sc25PiMyib4PwJS6G0C5AGfxgNneOB6r?usp=sharing

## Historial de integración

1. Crea el repositorio.
2. Agrega los módulos originales de las Tareas 2, 3 y 4.
3. Integra el control del banco de baterías (Tarea 2) y la configuración.
4. Integra el mapa de registros Phocos MPPT (Tarea 3).
5. Integra el módulo optimizado de servomotores (Tarea 4).
6. Agrega el programa principal, las pruebas y la medición de CPU.
7. Agrega el cuaderno de Google Colab.
8. Documenta la arquitectura, la ejecución y los resultados.
