# Solicitar datos al usuario
nombre = input("Ingresa tu nombre: ")
ciudad = input("Ingresa tu ciudad: ")

try:
    edad = int(input("Ingresa tu edad: "))
    if edad <= 0:
        raise ValueError
    print(f"Hola {nombre}, tienes {edad} años y vives en {ciudad}.")
except ValueError:
    print("Error: la edad debe ser un número entero positivo.")