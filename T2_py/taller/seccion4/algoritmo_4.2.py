contactos = {}
while True:
    op = input("1)Agregar 2)Buscar 3)Eliminar 4)Salir: ")
    if op == "1":
        n = input("Nombre: "); t = input("Teléfono: ")
        contactos[n] = t; print("Guardado.")
    elif op == "2":
        n = input("Buscar: ")
        t = contactos.get(n)
        print(t if t else "No encontrado.")
    elif op == "3":
        n = input("Eliminar: ")
        if n in contactos: del contactos[n]
        else: print("No existe.")
    elif op == "4": break