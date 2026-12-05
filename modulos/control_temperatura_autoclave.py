"""Tarea 2: control de temperatura de un autoclave de esterilizacion.

Simula el lazo de control con un limite de ciclos de muestreo y parada
de emergencia por sobretemperatura.
"""

LIMITE_MUESTREO = 40           # ciclos, segun frecuencia del datasheet
TEMPERATURA_INICIAL = 100      # grados Celsius
TEMPERATURA_CRITICA = 130
TEMPERATURA_MINIMA_ESTABLE = 115
TEMPERATURA_MAXIMA_ESTABLE = 121


def controlar_autoclave(temperatura=TEMPERATURA_INICIAL):
    """Ejecuta el lazo de control y retorna la temperatura final."""
    for ciclo in range(1, LIMITE_MUESTREO + 1):
        if temperatura > TEMPERATURA_CRITICA:
            print(f"[Ciclo {ciclo}] ALERTA CRITICA: parada de emergencia "
                  f"({temperatura} °C)")
            return temperatura
        if temperatura < TEMPERATURA_MINIMA_ESTABLE:
            print(f"[Ciclo {ciclo}] Calentando autoclave ({temperatura} °C)")
            temperatura += 2
        elif temperatura <= TEMPERATURA_MAXIMA_ESTABLE:
            print(f"[Ciclo {ciclo}] Fase estable de esterilizacion "
                  f"({temperatura} °C)")
        else:
            print(f"[Ciclo {ciclo}] Enfriamiento activo ({temperatura} °C)")
            temperatura -= 3
    print(f"Fin de la simulacion: {LIMITE_MUESTREO} ciclos de muestreo.")
    return temperatura


def main():
    """Punto de entrada del modulo."""
    controlar_autoclave()


if __name__ == "__main__":
    main()
