"""
#Ejercicio1
enero = int(input("digite la cantindad producida en enero: "))
febrero = int(input("digite la cantindad producida en febrero: "))
marzo = int(input("digite cantidad producida en marzo: "))

costo = enero*1.25 + febrero*1.38 + marzo *1.14

print (costo) 
print (f"las cantidades de enero,febrero y marzo son:")
print (f"{enero}, {febrero} y {marzo} con un costo ")
print (f"de ${costo:.2f}")

#Ejercicio2
dias = ["Lunes", "Martes", "Miercóles", "Jueves", "Viernes"]
lu = int(input("Lunes: "))
dias[0] = lu
print (dias)
ma = int(input("Martes: "))
dias[1] = lu
print (dias)
mi = int(input("Miércoles: "))
dias[2] = lu
print (dias)
jue = int(input("Jueves: "))
dias[3] = lu
print (dias)
vi = int(input("Viernes: "))
dias[4] = lu
print (dias)
print (f"la producción de la semana fue {lu+ma+jue+vi}")

#Ejercicio3
dias = ["LUNES", "MARTES", "MIERCOLES", "JUEVES", "VIERNES"]
lu = int(input())
dias[0] = lu
ma = int(input())
dias[1] = ma
mi = int(input())
dias[2] = mi
ju = int(input())
dias[3] = ju
vi = int(input())
dias[4]= vi
print(f"El dia LUNES se vendieron {dias[0]} productos")
print(f"El dia MARTES se vendieron {dias[1]} productos")
print(f"El dia MIERCOLES se vendieron {dias[2]} productos")
print(f"El dia JUEVES se vendieron {dias[3]} productos")
print(f"El dia VIERNES se vendieron {dias[4]} productos")

#Ejercicio4
alumnos = ("diego","franquito","calvito","aby","alvin","medranito","genesis")
ninio = int(input("ingrese el orden del niño que desea saber (1-7): "))
print (f"el alumno que ingreso como numero {ninio} es {alumnos[ninio-1]}")

#Ejercicio5
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
dominio = "@isnd.com"
print ("Sugerencias para correo: ")
print (f"1: {nombre.lower()}{apellido.lower()}{dominio}")
print (f"2: {nombre[0].lower()}{apellido.lower()}{dominio}")

#Ejercicio6
#mi solución
salary = input("ingrese su salario: ")
if salary[0] == "$":
    print (True)
else:
    print (False)

if salary.count("$") ==1:
    print(True)
else: 
    print(False)
    
#solución de alvin
salario = input("ingrese su salario: ")
print (salario[0] == "$")
print (salario.count("$") == 1)"""
    
#Ejercicio7


