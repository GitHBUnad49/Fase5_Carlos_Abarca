# ESCENARIO 5: Banco de baterías de 24 V (INA219)
voltios = 24.0            # voltaje nominal inicial
chequeo_baterias = True   # bandera de ejecución
ciclo = 0                 # contador de muestreos
MAX_CICLOS = 20           # evita bucle infinito
while chequeo_baterias and ciclo < MAX_CICLOS:
    ciclo += 1
    print(f"Ciclo {ciclo:02d} | {voltios:.1f} V -> ", end="")
    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False
    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0
    elif voltios >= 21 and voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2
    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5
