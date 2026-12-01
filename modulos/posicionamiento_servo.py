"""Escenario 5: posicionamiento de servomotores.

Refactorizado bajo PEP 8 y optimizado para la CPU.
"""

ANGULO_MINIMO = 0.0
ANGULO_MAXIMO = 180.0

angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo(angulos):
    """Convierte cada ángulo a entero (trunca)."""
    return [int(angulo) for angulo in angulos]


def verificar_limites_servo(angulos):
    """Alerta ángulos fuera del rango del servo."""
    alertas = 0
    for eje, angulo in enumerate(angulos):
        try:
            valido = ANGULO_MINIMO <= angulo <= ANGULO_MAXIMO
        except TypeError:
            print(f"ALERTA: lectura inválida, eje {eje}")
            alertas += 1
            continue
        if not valido:
            print(f"ALERTA: eje {eje} fuera de rango "
                  f"({angulo}°)")
            alertas += 1
    return alertas


def main():
    """Procesa las lecturas del brazo y reporta las alertas."""
    try:
        resultado = procesar_coordenadas_servo(angulos_eje_robot)
    except (TypeError, ValueError) as error:
        print(f"ERROR: lectura no convertible ({error})")
        verificar_limites_servo(angulos_eje_robot)
        return
    print("Lecturas procesadas:", len(resultado))
    print("Primeros 8 ángulos:", resultado[:8])
    print("Alertas de rango:",
          verificar_limites_servo(angulos_eje_robot))


if __name__ == "__main__":
    main()
