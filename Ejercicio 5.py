
#Asignamos la entrada de datos
Cliente = input ("¿Cual es el nombre del cliente?")
print("Hola" + Cliente)

Producto = input (" Ingrese el nombre del producto: ")
Precio = float(input (" Ingrese el precio del producto: "))

Cantidad =int(input (" Ingrese cantidad de productos comprados: "))
print(" La cantidad de producto es: ", type (Cantidad))

#Asignamos las constantes
IVA = 0.16
DESCUENTO = 0.10

#Mostrar datos
print(" Producto: ", type (Producto))
print(" Precio: ", type (Precio))
print(" Cantidad: ", type (Cantidad))

#Calculos
Subtotal = Precio * Cantidad
Descuento = Subtotal * DESCUENTO
iva = (Subtotal - Descuento) * IVA
total = Subtotal - Descuento + iva

#Resultado
print(" Ticket ")
print(" Cliente: " + Cliente)
print(" Producto a comprar: ", type (Producto))
print(f"Precio unitario: ${Precio:.2f}")
print(" La cantidad de producto es: ", Cantidad)
print(f"Subtotal: ${Subtotal:.2f}")
print(f"DESCUENTO (10%): -${Descuento:.2f}")
print(f"IVA (16%): +${iva:.2f}")
print(f"Total a pagar: ${total:.2f}")

