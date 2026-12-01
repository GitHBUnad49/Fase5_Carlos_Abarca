# Tarea 3 - Escenario 5: Controlador de carga solar Phocos MPPT
# Script de consulta segura sobre el diccionario anidado corregido

mppt_phocos = {
    "0x10": {"hardware_source": "PV_ARRAY", "max_safe_value": 150.0, "system_flag": True},
    "0x11": {"hardware_source": "BATTERY", "max_safe_value": 60.0, "system_flag": True},
    "0x15": {"hardware_source": "LOAD_RELAY", "max_safe_value": 20.0, "system_flag": False},
}
descripciones = {"0x10": "Voltaje del Arreglo FV",
                 "0x11": "Corriente de Carga de Bateria",
                 "0x15": "Estado del Relevador de Salida"}
MAX_INTENTOS = 3  # control numerico del ciclo de busqueda


def normalizar(texto):
    """Lleva '10', '0X10' o '0x010' al formato '0x10'; None si no es hex."""
    try:
        return "0x{:02X}".format(int(texto, 16))
    except ValueError:
        return None


def buscar_por_nombre(nombre):
    """Recorrido acotado al numero de registros existentes."""
    for i, (direccion, datos) in enumerate(mppt_phocos.items()):
        if i >= len(mppt_phocos):          # tope de seguridad
            break
        if datos.get("hardware_source") == nombre.upper():
            return direccion
    return None


def mostrar(direccion):
    registro = mppt_phocos.get(direccion)  # acceso seguro con .get()
    if registro is None:
        return False
    print("=" * 46)
    print(f" {direccion} -> {descripciones.get(direccion, 'N/D')}")
    print("=" * 46)
    for clave in ("hardware_source", "max_safe_value", "system_flag"):
        print(f" {clave:<16}: {registro.get(clave, 'N/D')}")
    print("=" * 46)
    return True


print("CONSULTA DE REGISTROS - CONTROLADOR PHOCOS MPPT")
print("Disponibles:", ", ".join(mppt_phocos), "| o por origen (ej. BATTERY)")
for intento in range(1, MAX_INTENTOS + 1):
    entrada = input(f"[{intento}/{MAX_INTENTOS}] Direccion hex o registro: ").strip()
    direccion = normalizar(entrada) if entrada else None
    if direccion not in mppt_phocos:
        direccion = buscar_por_nombre(entrada)
    if direccion and mostrar(direccion):
        print(" Consulta exitosa.")
        break
    print(f" >> ERROR CONTROLADO: '{entrada}' no existe en el mapa de registros.")
else:
    print(f" >> Limite de {MAX_INTENTOS} intentos alcanzado. Busqueda finalizada.")
print("Fin del programa.")
