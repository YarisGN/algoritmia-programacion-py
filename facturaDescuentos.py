""" Factura de camisas, jeans y zapatos aplicando descuentos """
nombre = input("Nombre del cliente")
pj = 1000   #int(input("¿Precio de cada Jeans?: "))
cj = 2      #int(input("¿Cuantos jeans comprara?: "))
pc = 2000   #int(input("¿Precio de cada camisa?: "))
cc = 2      #int(input("¿Cuantas camisa comprara ?: "))
pz = 1500   #int(input("¿Precio de los zapatos?: "))
cz = 2      #int(input("¿Cantidad de zapatos?: "))

# Subtotales
sj = pj*cj
sc = pc*cc
sz = pz*cz

# Aplica el descuento a los jeans - variante 1
if 1 <= cj <= 3:                # Si compra entre 1 a 3 -> 10%
    sj = sj * (1 - 10 / 100)
elif cj > 3:                    # +3 -> 20%
    sj = sj * (1 - 20 / 100) 
else:
    sj = sj                     # No se aplica descuento 
# Aplica el descuento a los camisas
if cc == 2:                     # Si compra 2 -> 500
    sc = sc - 500
elif cc == 3:                   # 3 -> 800
    sc = sc - 800
elif cc > 3:                    # +3 -> 1200
    sc = sc - 1200
else:
    sc = sc                     # No se aplica descuento
# Aplica el descuento a los zapatos
if cz >= 1:                     # Por c/par -> 20%  
    sz = sz * (1 - 20 / 100)    
else:
    sz = sz                     # No se aplica descuento
 
# Aplica el descuento a los jeans - variante 2
sj *= 0.9 if 1 <= cj <= 3 else 0.8 if cj > 3 else 1
sc -= 500 if cc == 2 else 800 if cc == 3 else 1200 if cc > 3 else 0
sz *= 0.8 if cz >= 1 else 1  

# Total
total = sj + sc + sz
iva = total * 0.19
total_con_iva = total + iva

#-------------------- Impresion de la factura --------------------
print("")
print("\t\t ALMACEN DE ROPA Y.G.")
print("\t\t Cliente: ",nombre)
print("\t # \t Nombre \t Precio \t Cant \t Subtotal")
print("\t -----------------------------------------------------------")
print("\t 1 \t Jeans \t\t ",pj," \t ",cj," \t ",sj,)
print("\t 2 \t Camisas \t ",pc," \t ",cc," \t ",sc,)
print("\t 3 \t Zapatos \t ",pz," \t ",cz," \t ",sz,)
print("\t -----------------------------------------------------------")
print("\t IVA (19%): \t\t\t\t\t $", iva)
print("\t El total a pagar es: \t\t\t\t $", total_con_iva)
print("")

