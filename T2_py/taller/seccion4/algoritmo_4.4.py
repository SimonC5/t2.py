entrada = input("Números separados por coma: ")
try:
    nums = [float(x.strip()) for x in entrada.split(",")]
    print(f"Máximo:   {max(nums)}")
    print(f"Mínimo:   {min(nums)}")
    print(f"Suma:     {sum(nums)}")
    print(f"Promedio: {sum(nums)/len(nums):.2f}")
except ValueError:
    print("Solo números separados por coma.")