# Fundamentos Python Dia 2

# Funciones integradas (Built in functions)
"""Python cuenta con muchas funciones integradas sin las necesidad de importarlas ni configurarlas. Ej: print(), 
len(), type(), etc."""

# Funciones mas usadas
print("Hello, World!") # Imprime el valor "Hello, World!"
print(len("Hello, World!")) # Cuenta le numero de caracteres que tiene el valor incluyendo los espacios
print(type("Hello, World!")) # Chequea el tipo de dato
print(str(10)) # Convierte el valor en un string
print(int("10")) # Converte el valor en un integer
print(float(10)) # Convierte el valor en un float
print(input("Ingresa tu nombre: ")) # Recibe informacion del usuario

help("keywords") # Imprime todas las palabras reservadas de Python
# help(str) Entrega informacion sobre string

# Variables
"""Las variables almacenan datos de una computadora. Una variable se refiere a una direccion de memoria donde se
almacenan los datos."""

# Operador de asignacion (=)
"""El signo igual (=) es un operador de asignacion, es decir, almacena datos dentro de la variable"""

# Argumento
"""Un argumento es un valor que se puede pasar como parametro o colocar entre parentesis."""
print("kako") # el texto "kako" es un argumento
print("Hello", ", ", "World", "!") # Puede tomar multiples argumentos, se han pasado cuatro argumentos
print(len("Hello, World!")) # Solo puede tomar un argumento 

# Ejemplos de variables
first_name = "kako"
last_name = "Torrent"
country = "Chile"
city = "Santiago"
age = 20
is_married = False
skills = ["Python", "Java", "SQL"]
person_info = {
   "firstname":"kako",
   "lastname":"Torrent",
   "country":"Chile",
   "city":"Santiago"
}

print("Nombre: ", first_name)
print("Apellido: ", last_name)
print("Pais: ", country)
print("Ciudad: ", city)
print("Edad: ", age)
print("¿Esta casado?: ", is_married)
print("Lenguajes: ", skills)
print("Informacion personal: ", person_info)

# Declarar multiples variables en una linea
print(first_name, last_name, country, city, age, is_married)

# Obtencion de datos del usuario mediante la funcion integral input()
name = input("Ingresa tu nombre: ")
age = input("Ingresa tu edad: ")

print(name)
print(age)
