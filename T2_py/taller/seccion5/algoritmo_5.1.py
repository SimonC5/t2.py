def saludar(nombre, hora):
    if   5 <= hora <= 12: saludo = "Buenos días"
    elif 13 <= hora <= 19: saludo = "Buenas tardes"
    else:                    saludo = "Buenas noches"
    return f"{saludo}, {nombre}!"

nombre = input("Tu nombre: ")
hora   = int(input("Hora actual (0-23): "))
print(saludar(nombre, hora))