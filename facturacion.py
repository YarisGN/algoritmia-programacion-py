""" Factura de camisas, jeans y zapatos """
nombre = input("Nombre del cliente")
pj = 1000   #int(input("¿Precio de cada Jeans?: "))
cj = 2      #int(input("¿Cuantos jeans comprara?: "))
pc = 2000   #int(input("¿Precio de cada camisa?: "))
cc = 3      #int(input("¿Cuantas camisa comprara ?: "))
pz = 1500   #int(input("¿Precio de los zapatos?: "))
cz = 2      #int(input("¿Cantidad de zapatos?: "))
sj = pj*cj
sc = pc*cc
sz = pz*cz
total = sj + sc + sz
#-------------------- Impresion de la factura --------------------
print("")
print("\t\t ALMACEN DE ROPA Y.G.")
print("\t\t Cliente: ",nombre)
print("\t # \t Nombre \t Precio \t Cant \t Subtotal")
print("\t -----------------------------------------------------------")
print("\t 1 \t Jeans \t\t ",pj," \t ",cj," \t ",sj,)
print("\t 2 \t Camisas \t ",pc," \t ",cc," \t ",sc,)
print("\t 3 \t Zapatps \t ",pz," \t ",cz," \t ",sz,)
print("\t -----------------------------------------------------------")
print("\t El total a pagar es: \t\t\t\t $", total)
print("")

