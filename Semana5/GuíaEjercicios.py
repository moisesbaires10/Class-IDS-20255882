"""#SECCIÓN 1

nombre = "moises"
ciudad = "santa tecla"
profesión = "estudiante"
edad = "19"
print (f"Hola, mi nombre es {nombre}, tengo {edad} años, vivo en {ciudad} y soy un {profesión}")

#Una variable sirve para guardar valores numericos o textules

bienvenida = "Bienvenido al curso de Phyton"
print (bienvenida)

AnioActual = 2025
AnioNacimiento = 2006

print (f"Mi edad actual es: {AnioActual-AnioNacimiento}")

pi = 3.14159265359

print (f"el valor aproximado de pi es: {pi}")

#la diferencia entre una variable entero y una de cadena es que la entero sirve para asignar numeros y la cadena sirve para guardar cadenas de texto

#SECCIÓN 2

nombreUsuario = input("¿Cuál es tu nombre?")
print (f"hola {nombreUsuario}")

edadUsuario = int(input("¿Cuál es tu edad?"))
print (f"el doble de tu edad es {edadUsuario*2}")

numero1 = int(input("dime un numerito"))
numero2 = int(input("ahora dime otro numerito"))
suma = numero1 + numero2
print (f"la suma de ambos numeros es {suma}")

numeroDecimal = float(input("dime un numero decimal "))
print(f"el numero que me diste, al dividirlo entre dos, da como resultado {numeroDecimal/2}")

#ya no quise seguir haciendo lo otro xd, me da weba 

#Sección3
a = 7
print(a>5)

x = 10
y = 10

print (x is not y)

numero = int(input())
print (numero % 2 == 0)

a = int(input())
b = int(input())
print(f"¿El primero es mayor o igual que el segundo? {a>=b}")

edad = int(input())
if edad >=18:
    print("Tienes edad suficiente para votar")
else: 
    print("Aun no puedes votar")
    
#Sección4
producto = "Pan"
precio = 1.50
cantidad = 4
total = precio * cantidad
print ("PRODUCTO PRECIO CANTIDAD TOTAL")
print (f"{producto}      {precio}    {cantidad}      {total}")"""
