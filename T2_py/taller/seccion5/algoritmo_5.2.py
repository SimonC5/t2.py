def calcular_promedio(lista):
    if not lista:
        return None  # Lista vacía → no hay promedio
    return sum(lista) / len(lista)

entrada = input("Números separados por coma: ")
nums = [float(x.strip()) for x in entrada.split(",") if x.strip()]

resultado = calcular_promedio(nums)
if resultado is None:
    print("Lista vacía, no hay promedio.")
else:
    print(f"Promedio: {resultado:.2f}")