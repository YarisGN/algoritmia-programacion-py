""" Una persona lanza una moneda:
Si sale cara, dependiendo de su rango de edad: si esta entre 1 y 19 años gana $10,000, si esta entre 20 y 39 años 
gana $20,000 y mas de 39 gana $30,000;
Si sale sello, dependiendo de sus estudios: si curso primaria gana $5,000, si es bachiller gana $9,000, 
si es universitario gana $20,000, si es profesional gana $30,000, si no tiene estudios gana $3,000. 
Desarrolle un algoritmo que determine cuanto gano la persona especificando con mensajes el caso sucedido.
"""
import random

opciones_moneda = ["Cara", "Sello"]
resultado = random.choice(opciones_moneda)
mensaje = ""

print(f"El resultado del lanzamiento de la moneda es: {resultado}") 

# Cuando sale Cara
if resultado == "Cara":
    edad = int(input("Cuantos años tienes? "))
    mensaje = "La ganancia total es: $10,000" if 1 <= edad <= 19 else "La ganancia total es: $20,000" if 20 <= edad <= 39 else "La ganancia total es: $30,000" if edad > 39 else "No ingresaste una edad válida. No aplica ganancia."

# Cuando sale Sello 
elif resultado == "Sello":
    print("Ingrese una de las siquentes opciones: primaria, bachiller, universitario, profesional, no tiene estudios")
    estudios = str(input("Nivel de estudio: ")).lower()
    mensaje = "La ganancia total es: $5,000" if estudios == "primaria" else "La ganancia total es: $9,000" if estudios == "bachiller" else "La ganancia total es: $20,000" if estudios == "universitario" else "La ganancia total es: $30,000" if estudios == "profesional" else "La ganancia total es: $3,000" if estudios == "no tiene estudios" else "Nivel de estudio no reconocido. No aplica ganancia."

print("\n--- Resultado ---")
print(mensaje)

