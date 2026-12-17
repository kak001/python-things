# Dia 2 de 30 Days Of Python Challenge

# Nivel 1
# 1. Declara una variable llamada nombre y asígnale un valor.
name = "Joaquin"

# 2. Declara una variable llamada apellido y asígnale un valor.
last_name = "Torrent"

# 3. Declara una variable con nombre completo y asígnale un valor.
full_name = "Joaquin Antonio Torrent Jara"

# 4. Declara una variable de país y asígnale un valor.
country = "Chile"

# 5. Declara una variable de ciudad y asígnale un valor.
city = "Santiago"

# 6. Declara una variable de edad y asígnale un valor.
age = 20

# 7. Declara una variable de año y asígnale un valor.
year = 2026

# 8. Declara una variable llamada is_married y asígnale un valor.
is_married = False

# 9. Declara una variable llamada is_true y asígnale un valor.
is_true = True

# 10. Declara una variable llamada is_light_on y asígnale un valor
is_light_on = True

# 11. Declarar varias variables en una sola línea
multi_variables = 20, "kako", True, 3.14, ["Python", "Java", "SQL"]

# Nivel 2
# 1. Comprueba el tipo de datos de todas tus variables usando la función integrada type().
print(type(name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(multi_variables))

# 2. Utilizando la función integrada len() , encuentra la longitud de tu nombre.
print(len(name))

# 3. Compara la longitud de tu nombre y tu apellido.
print("Longitud nombre:", len(name), "| Longitud apellido:", len(last_name))

# 4. Declara 5 como num_one y 4 como num_two.
num_one = 5
num_two = 4

# 5. Suma num_one y num_two y asigna el valor a una variable total.
sum_num = num_one + num_two
print(sum_num)

# 6. Resta num_two de num_one y asigna el resultado a una variable llamada diff.
diff_num = num_two - num_one
print(diff_num)

# 7. Multiplica num_two y num_one y asigna el valor a una variable producto.
mult_num = num_two * num_one
print(mult_num)

# 8. Divide num_one entre num_two y asigna el resultado a una variable de división.
div_num = num_one / num_two
print(div_num)

# 9. Utilice la división modular para hallar num_two dividido por num_one y asigne el valor a una variable llamada resto.
remainder = num_two % num_one
print(remainder)

# 10. Calcula num_one elevado a la potencia de num_two y asigna el valor a una variable exp.
exp_num = num_one ** num_two
print(exp_num)

# 11. Calcula la división entera de num_one entre num_two y asigna el valor a una variable llamada floor_division.
floor_division = num_one // num_two
print(floor_division)

""" 12. El radio de un círculo es de 30 metros.
1. Calcula el área de un círculo y asigna el valor a una variable llamada area_of_circle.
2. Calcula la circunferencia de un círculo y asigna el valor a una variable llamada circum_of_circle.
3. Toma el radio como input del usuario y calcula el área."""
# 1.
radius = 30
pi = 3.14
circle_area = pi * radius ** 2
print(circle_area)

# 2.
constant = 2
circum_of_circle = constant * pi * radius
print(circum_of_circle)

# 3.
user_input = int(input("Ingresa un area: "))
user_circle_area = pi * user_input ** 2
print("Area del circulo del usuario:", user_circle_area)

""" 13. Utilice la función de entrada integrada para obtener el nombre, apellido, país y edad de un usuario 
y almacene el valor en sus nombres de variables correspondientes."""

user_first_name = input("Ingresa tu nombre: ")
user_last_name = input("Ingresa tu apellido: ")
user_country = input("Ingresa tu pais: ")
user_age = int(input("Ingresa tu edad: "))
print("=== DATOS DEL USUARIO ===")
print("Nombre:", user_first_name)
print("Apellido:", user_last_name)
print("Pais:", user_country)
print("Edad:", user_age)

""" 14. Ejecuta help('keywords') en la consola de Python o en tu archivo para comprobar las palabras reservadas
o palabras clave de Python."""
help("keywords")
