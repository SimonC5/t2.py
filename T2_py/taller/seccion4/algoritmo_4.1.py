compras = []
while True:
    print("\n1)Agregar  2)Eliminar  3)Ver  4)Salir")
    op = input("Opción: ")
    if   op == "1":
        prod = input("Producto: ")
        compras.append(prod)
        print(f"'{prod}' agregado.")
    elif op == "2":
        prod = input("Producto a eliminar: ")
        if prod in compras: compras.remove(prod)
        else: print("No encontrado.")
    elif op == "3": print("Lista:", compras)
    elif op == "4": break