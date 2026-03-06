suma = 0
while True:
    try:
        n = float(input("Número (0 para terminar): "))
    except ValueError:
        print("Solo números."); continue
    if n == 0: break
    suma += n
print(f"Suma total: {suma}")