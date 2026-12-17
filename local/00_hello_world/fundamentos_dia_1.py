# Sangria de Python (Python Indentation)
"""La sangria en python son espacios en blancos dentro de un texto y esto causa un error, debido a que python
usa la sangria para crear bloques de codigo, otros lenguajes usan llaves para crear bloques de codigo"""

# Comentarios (Comments)
"""Los comentarios mejoran la legibilidad del codigo y permiten a los devs dejar notas dentro del codigo. Python
considera texto cuando se usa hastag o almohadilla (#) y el codigo no ejecuta esas lineas cuando el codigo corre"""

# Comentario en multiples lineas (Multiline Comment)
"""Los comentarios multilineas ayudan a la hora de escribir texto largos sin la necesidad de poner un hashtag
cada vez que se escribe en otra linea"""

# Tipo de Datos (Data Types)
# Numeros
# Numeros enteros (Ej: -2, 20, 100, etc.)
# Numeros decimales (Ej: 3.14, 16.5, 99.9, etc.)
# Numeros complejos (Ej: 1 + j, 2 + 4j, etc)

# Cadena (String)
# Cadena de caracteres, se escribe en comillas simples o dobles
'kako'
"joako"

# Booleanos (Booleans)
# Un dato booleano es siempre verdadero (True) o falso (False)
True # ¿La luz esta encendida? Si esta encendida, el valor es True
False # ¿La luz esta encendida? Si esta apagada, el valor es False

# Lista (List)
# Una lista en Python, es una coleccion ordenada que permite almacenar elementos de distintos tipos de datos
[0, 1, 2, 3, 4, 5] # Todos son del mismo tipo de dato - una lista de numeros (int)
['Platano', 'Frutilla', 'Manzana', 'Naranja']  # Todos son del mismo tipo de dato - una lista de frutas (str)
["Chile", "España", "Suecia", "Japon"] # Todos son del mismo tipo de dato - una lista de paises (str)
['Platano', 20, True, 3.14] # Todos los datos tipos de los elementos son distintos - string, integer, boolean y un float

# Diccionario (Dictionary)
# Un diccionario en Python es una coleccion desordenada de datos en formato de pares clave-valor
{
    "nombre":"kako",
    "apellido":"Torrent",
    "pais":"Chile",
    "edad":20,
    "esta_casado":False,
    "lenguajes":["Python", "Java", "SQL"]
}

# Tupla (Tuple)
"""Una tupla es una coleccion ordenada de elementos de diferentes tipos de datos, como una lista, pero una vez
creada, las tuplas NO se pueden modificar, son unmutables"""
("kako", "pato", "lili", "vicky") # Nombres
("Sol", "Mercurio", "Venus", "Tierra", "Marte", "Jupiter", "Saturno", "Urano", "Neptuno") # Sistema solar

# Conjunto (Set)
"""Un conjunto es una coleccion de tipos de datos similar a una lista y una tupla. A diferencia de estas, un
conjunto no es una coleccion ordenada de elementos"""
{2, 3, 4, 5}
{3.14, 1.0, 99.9} # En un conjunto el orden no es importante

# Comprobar tipo de dato (type)
print(type(10))
print(type(3.14))
print(type(1 +3j))
print(type("kako"))
print(type([1, 2, 3]))
print(type({"edad":20}))
print(type(("kako", "pato", "lili", "vicky")))
print(type({3.14, -2.99, 6.7}))