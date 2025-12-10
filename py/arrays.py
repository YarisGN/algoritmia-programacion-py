import os 
import modulos as m


# Programa principal 
# Listas en python 
redes = ['', 'Tik tok', 'Facebook', 'Youtube']
seguidos = ['',200, 500, 700]

# Metodo que permite agregar mas datos a una lista ya existente 
redes.append("Instagram")
seguidos.append(400)

# Llamando al menu
while True:
    op = m.menu()
    if op == 1:
        m.imprimir(redes, seguidos)
    elif op == 2:
        casillas = int(input("Que casilla quieres ver? "))
        m.imprimir1(redes, seguidos, casillas)
    elif op == 3:
        print("Gracias por usar nuestros servicios...")
        break
    else:
        print("Opcion incorrecta, vuelva a intentar")




