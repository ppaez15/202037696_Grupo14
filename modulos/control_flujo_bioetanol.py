"""Tarea 2 - Escenario 4: control de flujo en destiladora de bioetanol.

Simula el lazo de control de un flujometro electromagnetico con un
maximo de 50 ciclos de muestreo por lote.
"""

CICLOS_MAXIMOS = 50
CAUDAL_MINIMO_OPTIMO = 12.0   # L/min
CAUDAL_MAXIMO_OPTIMO = 18.0   # L/min
CAUDAL_CRITICO = 25.0         # L/min, turbulencia destructiva


def regular_caudal(caudal_inicial):
    """Ejecuta el lazo de control y retorna el caudal final del lote.

    Retorna None si el lote se descarta por turbulencia.
    """
    caudal = float(caudal_inicial)
    for ciclo in range(1, CICLOS_MAXIMOS + 1):
        print(f"\nCiclo {ciclo}: caudal actual = {caudal:.1f} L/min")
        if caudal > CAUDAL_CRITICO:
            print("VALIDACION: Lote descartado por turbulencia.")
            return None
        if caudal < CAUDAL_MINIMO_OPTIMO:
            print("Ajuste: Abriendo electrovalvula de entrada.")
            caudal += 1.5
        elif caudal <= CAUDAL_MAXIMO_OPTIMO:
            print("Ajuste: Caudal de destilacion en zona optima.")
            caudal += 0.1
        else:
            print("Ajuste: Cerrando compuerta por exceso de flujo.")
            caudal -= 2.0
    return caudal


def main():
    """Pide el caudal inicial y ejecuta el lazo con manejo de errores."""
    try:
        caudal_inicial = float(input("Caudal inicial (L/min): "))
    except ValueError:
        print("ERROR: el caudal debe ser un numero, se usa 10.0 L/min.")
        caudal_inicial = 10.0
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada interrumpida. Fin del programa.")
        return
    resultado = regular_caudal(caudal_inicial)
    if resultado is not None:
        print(f"\nLote terminado con caudal final de {resultado:.1f} L/min")


if __name__ == "__main__":
    main()
