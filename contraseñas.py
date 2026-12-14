# ============================================================
#  GENERADOR SEGURO DE CONTRASEÑAS
#  Proyecto Integrador - Lógica de Programación (UIDE)
#  Autor: Rafael Ricardo Lima Bernabé
# ============================================================

# random permite elegir un carácter al azar.
import random

print("=== GENERADOR SEGURO DE CONTRASEÑAS ===")

# Caracteres disponibles
minusculas = "abcdefghijklmnopqrstuvwxyz"
mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digitos = "0123456789"
simbolos = "!@#$%&*?-_+="

# 1. Cuántas contraseñas generar
cantidad = int(input("¿Cuántas contraseñas desea generar? "))
while cantidad <= 0:
    print("Error: la cantidad debe ser mayor que 0.")
    cantidad = int(input("¿Cuántas contraseñas desea generar? "))

# 2. Longitud de cada contraseña
longitud = int(input("Longitud de la contraseña (8 a 64): "))
while longitud < 8 or longitud > 64:
    print("Error: la longitud debe estar entre 8 y 64.")
    longitud = int(input("Longitud de la contraseña (8 a 64): "))

# 3. Tipos de caracteres (las minúsculas siempre se incluyen)
alfabeto = minusculas
tipos = 1

respuesta = input("¿Incluir mayúsculas? (s/n): ")
if respuesta == "s":
    alfabeto = alfabeto + mayusculas
    tipos = tipos + 1

respuesta = input("¿Incluir números? (s/n): ")
if respuesta == "s":
    alfabeto = alfabeto + digitos
    tipos = tipos + 1

respuesta = input("¿Incluir símbolos? (s/n): ")
if respuesta == "s":
    alfabeto = alfabeto + simbolos
    tipos = tipos + 1

# 4. Generar las contraseñas
print()
print("=== CONTRASEÑAS GENERADAS ===")
for i in range(1, cantidad + 1):
    contrasena = ""
    for j in range(longitud):
        contrasena = contrasena + random.choice(alfabeto)
    print(f"Contraseña {i}: {contrasena}")

# 5. Fortaleza según longitud y tipos de caracteres
if longitud >= 16 and tipos >= 3:
    fortaleza = "Muy fuerte"
elif longitud >= 12 and tipos >= 3:
    fortaleza = "Fuerte"
elif longitud >= 8 and tipos >= 2:
    fortaleza = "Media"
else:
    fortaleza = "Débil"

# 6. Resumen
print()
print("=== RESUMEN ===")
print(f"Contraseñas generadas: {cantidad}")
print(f"Longitud: {longitud} caracteres")
print(f"Tipos de caracteres usados: {tipos} de 4")
print(f"Fortaleza: {fortaleza}")