""" Averiguar si un numero es positivo o negativo """
""" Version 1 """
numero = int(input("Ingrese un numero"))
if numero > 0: 
    print("Es positivo")
else:
    if numero == 0: 
        print("Es neutro")
    else: 
        print("Es negativo")