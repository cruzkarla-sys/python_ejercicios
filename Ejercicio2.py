
#-Casting básico
#Implicita: int + float automaticacmnete
resultado = 5 + 2.0
print(resultado)
print(type(resultado))

#Emplicita: str a int
texto_numero = "42"
numero_real = int(texto_numero)
print(numero_real + 8)

#Emplicita: int a str para concatenar
Edad = 18
mensaje = "Hola, soy Karla y mi edad es " + str(Edad)
print(mensaje)

#Float a int
precio = 10.85
print(int(precio))

#Para redondear un numero
numero = 7.35
redondeado = round(numero)
print(redondeado)

#Simularemos input con variables fijas
dato_usuario = "25"
print(type(dato_usuario))

edad_correcta = int(dato_usuario)
print(edad_correcta + 5)

#Escribe un programa que pida al usuario su nombre (str) y su año de nacimiento (int): Calcula e imprime su edad aproximada restando al año actual (2026).
nombre = str(input("Ingresa tu nombre "))
año_de_nacimiento = int(input("Ingresa tu año de nacimiento"))

edad_correcta = int(año_de_nacimiento)
print(2026 - año_de_nacimiento)

#Identificador : El nombre que le brindamos a una funcion, a una variable o a una constante
#Variable : Una variable es un espacio de memoria con un identificador que almacena un valor
#Constante : Es un valor ya definido
