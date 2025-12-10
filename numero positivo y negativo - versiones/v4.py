""" Averiguar si un numero es positivo o negativo """
""" Version 4 """


numero = int(input("Ingrese un numero"))
match numero:
    case 0:         print("Es neutro")
    case p if p>0:  print("Es positivo")
    case p if p<0:  print("Es negativo")