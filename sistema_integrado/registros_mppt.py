"""Mapa de registros del controlador de carga Phocos MPPT (Tarea 3).

Las sub-claves hardware_source, max_safe_value y system_flag son las
que exige el mapa de memoria del escenario. La descripción y la unidad,
que antes estaban en un diccionario aparte, quedan dentro de cada
registro.
"""

from configuracion import MAX_INTENTOS_CONSULTA

REGISTROS_MPPT = {
    "0x10": {
        "descripcion": "Voltaje del arreglo FV",
        "unidad": "V",
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "descripcion": "Corriente de carga de la batería",
        "unidad": "A",
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "descripcion": "Estado del relevador de salida",
        "unidad": "A",
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

CAMPOS_REGISTRO = ("hardware_source", "max_safe_value", "system_flag")


def normalizar_direccion(texto):
    """Lleva '10', '0X10' o '0x010' al formato '0x10'; None si no es hex."""
    try:
        return f"0x{int(texto, 16):02X}"
    except ValueError:
        return None


def buscar_por_origen(origen):
    """Devuelve la dirección cuyo hardware_source coincide, o None."""
    origen = origen.strip().upper()
    for direccion, registro in REGISTROS_MPPT.items():
        if registro["hardware_source"] == origen:
            return direccion
    return None


def resolver_consulta(texto):
    """Acepta una dirección hexadecimal o un origen de hardware."""
    texto = texto.strip()
    if not texto:
        return None
    direccion = normalizar_direccion(texto)
    if direccion in REGISTROS_MPPT:
        return direccion
    return buscar_por_origen(texto)


def describir_registro(direccion):
    """Devuelve la ficha de un registro como texto, o None si no existe."""
    registro = REGISTROS_MPPT.get(direccion)
    if registro is None:
        return None
    separador = "=" * 46
    filas = [separador, f" {direccion} -> {registro['descripcion']}",
             separador]
    for campo in CAMPOS_REGISTRO:
        filas.append(f" {campo:<16}: {registro[campo]}")
    filas.append(separador)
    return "\n".join(filas)


def verificar_lectura(direccion, valor):
    """Indica si una lectura no supera el max_safe_value del registro."""
    registro = REGISTROS_MPPT.get(direccion)
    if registro is None:
        return False
    return valor <= registro["max_safe_value"]


def consultar_registros(leer=input, max_intentos=MAX_INTENTOS_CONSULTA):
    """Consulta interactiva con un número máximo de intentos.

    El parámetro leer permite reemplazar el teclado por otra fuente de
    datos, por ejemplo en las pruebas automáticas.
    """
    print("CONSULTA DE REGISTROS - CONTROLADOR PHOCOS MPPT")
    print("Disponibles:", ", ".join(REGISTROS_MPPT),
          "| o por origen (ej. BATTERY)")
    for intento in range(1, max_intentos + 1):
        entrada = leer(f"[{intento}/{max_intentos}] Dirección hex u origen: ")
        direccion = resolver_consulta(entrada)
        if direccion:
            print(describir_registro(direccion))
            print("[OK] Consulta exitosa.")
            return direccion
        print(f"[ALERTA] '{entrada.strip()}' no existe en el mapa "
              "de registros.")
    print(f"[ALERTA] Límite de {max_intentos} intentos alcanzado. "
          "Búsqueda finalizada.")
    return None


if __name__ == "__main__":
    consultar_registros()
