nombres = ["Ana", "Luis", "María", "Pedro", "Sofía"]
buscar = input("Nombre a buscar: ")
encontrado = False

for i, nombre in enumerate(nombres):
    if nombre.lower() == buscar.lower():
        print(f"✓ '{nombre}' encontrado en posición {i}")
        encontrado = True
        break

if not encontrado:
    print(f"✗ '{buscar}' no está en la lista.")