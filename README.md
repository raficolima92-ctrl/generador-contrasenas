# Generador seguro de contraseñas

Proyecto Integrador de la asignatura **Lógica de Programación**, Universidad Internacional del Ecuador (UIDE).

## Integrantes

- Rafael Ricardo Lima Bernabé

## Fecha

13 de diciembre de 2026

## Video demostrativo

https://youtu.be/foTffzlvR-0

## Objetivo del sistema

Generar contraseñas aleatorias y difíciles de adivinar, con la longitud y los tipos de caracteres que elija el usuario, e indicar qué tan fuertes son. Así se evita que las personas usen contraseñas cortas, predecibles o repetidas.

## Descripción de funcionalidades

| N.º | Funcionalidad | Estructura que usa |
|---|---|---|
| 1 | Pide cuántas contraseñas generar y valida que sea mayor que 0 | `input`, `while` |
| 2 | Pide la longitud y valida que esté entre 8 y 64 caracteres | `input`, `while` |
| 3 | Permite incluir mayúsculas, números y símbolos (las minúsculas siempre se incluyen) | `if` |
| 4 | Genera cada contraseña eligiendo caracteres al azar | `for` anidado, `random.choice()` |
| 5 | Calcula la fortaleza: Débil, Media, Fuerte o Muy fuerte | `if / elif / else` |
| 6 | Muestra un resumen final | `print` |

La contraseña solo se muestra en pantalla: el programa no la guarda en ningún archivo.

## Cómo ejecutarlo

Requiere Python 3 (no necesita instalar librerías adicionales).

```bash
python3 contraseñas.py
```

Ejemplo de uso:

```
¿Cuántas contraseñas desea generar? 3
Longitud de la contraseña (8 a 64): 16
¿Incluir mayúsculas? (s/n): s
¿Incluir números? (s/n): s
¿Incluir símbolos? (s/n): s

=== CONTRASEÑAS GENERADAS ===
Contraseña 1: fQ$KGi739vRC%+1p
Contraseña 2: 3&Sr0+q+l+SDCc7F
Contraseña 3: R5J!AcVc2yVq1LW3

=== RESUMEN ===
Contraseñas generadas: 3
Longitud: 16 caracteres
Tipos de caracteres usados: 4 de 4
Fortaleza: Muy fuerte
```

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `contraseñas.py` | Código completo del programa |
| `diagrama_casos_de_uso.png` | Diagrama de funcionalidad (casos de uso) |
| `Diagrama de flujo - generador contrasenas.png` | Diagrama de flujo hecho en RAPTOR |
| `generador de contrasenas.rap` | Archivo original de RAPTOR |
| `diagrama_arquitectura.png` | Arquitectura del sistema |

## Herramientas utilizadas

Python 3, RAPTOR (diagrama de flujo), Visual Studio Code y GitHub.
