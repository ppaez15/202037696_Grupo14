# 202037696_Grupo14 – Sistema integrado de control industrial

Curso Lenguajes Interpretados (202037696), UNAD – Tarea 5.

## Estructura
- `modulos/`: scripts de control (Tarea 2), diccionarios de datasheets
  (Tarea 3) y modulos optimizados (Tarea 4) de cada integrante.

| Modulo | Autor | Descripcion |
|---|---|---|
| control_flujo_bioetanol.py | Pedro Paez | Lazo de control de flujo (T2) |
| registros_mpu6050.py | Pedro Paez | Registros del acelerometro MPU6050 (T3) |
| posicionamiento_servo.py | Pedro Paez | Servomotores optimizados para CPU (T4) |
| fase2.py | Victor Orduz | Control de temperatura de autoclave (T2) |
| fase3.py | Victor Orduz | Registros del sensor BME680 (T3) |

## Roles
| Rol | Integrante |
|---|---|
| Lider de Integracion | Pedro Antonio Paez Gonzalez |
| Auditor PEP 8 | Jesus Antonio Sanguino Meza |
| Revisor de Calidad | Victor Fabiany Orduz Corredor |
| Redactor Tecnico | Por definir |

## Como aportar
1. `git clone https://github.com/ppaez15/202037696_Grupo14.git`
2. `git checkout -b aporte-sunombre`
3. Copiar los archivos `.py` en `modulos/`.
4. `git add`, `git commit -m "Agrega ..."` y `git push -u origin aporte-sunombre`
5. Abrir un Pull Request hacia `main`. El Lider lo fusiona.
