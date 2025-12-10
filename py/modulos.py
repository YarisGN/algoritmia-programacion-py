import os


def imprimir(redes, seguidos):
    # Impresion de todos los datos
    print("")
    print("______________________________________________________")

    print("#\tRed social\tseguidores")
    for i in range(len(redes)):
        print(i,"\t",redes[i],"\t",seguidos[i])
    print("______________________________________________________")
    pare()


def pare():
    input("Enter para seguir...")


def imprimir1(redes, seguidos, i):
    print("datos consultados: fila",i, "red social: ", redes[i], "# de seguidores: ", seguidos[i])
    pare()


def menu():
    os.system("cls")
    print("")
    print("---------Menu de redes--------")
    print("1. Imprimir todas las redes")
    print("2. Consulta una red")
    print("3. Finalizacion")
    op = int(input("Escoja opcion entre 1 y 3..."))
    return op

