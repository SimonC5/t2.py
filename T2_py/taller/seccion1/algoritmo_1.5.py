print("=== Convertidor de Unidades ===")
print("1) Celsius → Fahrenheit")
print("2) Kilómetros → Millas")
print("3) Kilogramos → Libras")

opcion = input("Elige una opción (1-3): ")

try:
    valor = float(input("Ingresa el valor: "))

    if   opcion == "1":
        resultado = valor * 9 / 5 + 32
        print(f"{valor}°C = {resultado:.2f}°F")
    elif opcion == "2":
        resultado = valor * 0.621371
        print(f"{valor} km = {resultado:.2f} millas")
    elif opcion == "3":
        resultado = valor * 2.20462
        print(f"{valor} kg = {resultado:.2f} libras")
    else:
        print("Opción no válida.")
except ValueError:
    print("Error: ingresa un número válido.")