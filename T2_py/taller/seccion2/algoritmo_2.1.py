try:
    edad = int(input("Ingresa tu edad: "))
    if edad < 0:
        print("Edad no válida.")
    elif edad <= 12:
        print("Categoría: Niño")
    elif edad <= 17:
        print("Categoría: Adolescente")
    elif edad <= 64:
        print("Categoría: Adulto")
    else:
        print("Categoría: Adulto mayor")
except ValueError:
    print("Ingresa un número entero.")