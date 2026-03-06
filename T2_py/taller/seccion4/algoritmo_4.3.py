inventario = [
    {"nombre": "Manzana", "precio": 1.5, "stock": 100},
    {"nombre": "Pan",     "precio": 0.8, "stock":  50},
]

nombre = input("Producto a actualizar: ")
nuevo_precio = float(input("Nuevo precio: "))

for item in inventario:
    if item["nombre"].lower() == nombre.lower():
        item["precio"] = nuevo_precio
        print(f"Precio de {nombre} actualizado a ${nuevo_precio}")
        break
else:
    print("Producto no encontrado.")
