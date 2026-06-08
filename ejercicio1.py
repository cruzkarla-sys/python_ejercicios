
#Este es un comentario en linea
#Este es un comentario
#Que ocupa varias líneas

""""
Este es otro ejemplo
"""

entero = 42 #numeros enteros
decimal = 3.1416 #Numeros decimales (float)
logico = True #Boolean
nombre = "Karla" #String


print(type(entero))
print (entero)
print(type(decimal))
print(type(logico))
print(type(nombre))

#Declara variables que almacene su nombre,apellido paterno,apellido materno,estatura y edad

nombre = "Karla"
apellido= "Cruz"
Apellido= "Montes"
edad = 18
estatura = 1.56


print(nombre)
print(apellido)
print(Apellido)
print(edad)
print(estatura)

#list, tuple, set, dict,arrays, range, frozenset

nombreMateria = "Programación"
print(nombreMateria[0])
print(nombreMateria[-1])
print(nombreMateria[0:6])

#List - mutable
calificaciones = [8.5,9.0,7.5,9.5]
calificaciones.append(6.5)
calificaciones [0] = 8.0 #Cambiar calificacion 8.5
print(calificaciones)

#tuple - inmutable
coordenadas = [19.4326, - 99.1332]
print(coordenadas,{0})

#dict - clave:valor
alumno = {"nombre":"Karla","Edad": 18, "promedio": 9.4}
print(alumno,{"nombre"})
alumno["promedio"] = 9.6
print (alumno)

#Crea un diccionario con tus datos: nombre, edad y materia favorita. Imprime solo tu nombre accediendo a la clave correcta.

diccionario = {"nombre": "Karla", "Edad": 18,"materia favorita": "English"}
print(alumno,{"nombre"})
               
