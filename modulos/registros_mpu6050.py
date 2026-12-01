"""Consulta segura del mapa de registros del sensor MPU6050.

Tarea 3 - Lenguajes Interpretados (202037696), Escenario 2.
Permite buscar un registro por direccion hexadecimal (ej. 0x3B) o por
nombre (ej. PWR_MGMT_1) usando accesos seguros con .get().
"""

MAX_INTENTOS = 3  # Control numerico del ciclo de busqueda

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def normalizar_direccion(texto):
    """Convierte '0x3b' o '0X3B' al formato de las claves: '0x3B'."""
    return "0x" + texto[2:].upper()


def buscar_registro(consulta):
    """Retorna (direccion, datos) del registro o None si no existe."""
    consulta = consulta.strip()

    if consulta.lower().startswith("0x"):
        direccion = normalizar_direccion(consulta)
        datos = registro_mpu.get(direccion)
        if datos is not None:
            return direccion, datos
        return None

    for direccion, datos in registro_mpu.items():
        if datos.get("register_name", "").upper() == consulta.upper():
            return direccion, datos
    return None


def mostrar_registro(direccion, datos):
    """Imprime de forma ordenada las especificaciones del registro."""
    print("-" * 40)
    print(f"Direccion      : {direccion}")
    print(f"Registro       : {datos.get('register_name', 'No definido')}")
    print(f"Mascara de bits: 0x{datos.get('bit_mask', 0):02X}")
    print(f"Muestreo (Hz)  : {datos.get('sampling_rate', 'No definido')}")
    print("-" * 40)


def main():
    print("=== Consulta de registros MPU6050 ===")
    print("Registros disponibles:", ", ".join(registro_mpu))

    intento = 0
    while intento < MAX_INTENTOS:
        intento += 1
        try:
            consulta = input(
                f"\n[{intento}/{MAX_INTENTOS}] Direccion hex o nombre "
                "(o 'salir'): "
            )
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida. Fin del programa.")
            return

        if consulta.strip().lower() == "salir":
            print("Consulta finalizada por el usuario.")
            return

        resultado = buscar_registro(consulta)
        if resultado is None:
            print(f"Error controlado: el registro '{consulta.strip()}' "
                  "no existe en el mapa del MPU6050.")
        else:
            mostrar_registro(*resultado)

    print(f"\nSe alcanzo el limite de {MAX_INTENTOS} consultas. "
          "Fin del programa.")


if __name__ == "__main__":
    main()
