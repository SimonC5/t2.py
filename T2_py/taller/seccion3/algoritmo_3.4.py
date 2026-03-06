while True:
    try:
        n = int(input("Tabla del número: "))
    except ValueError:
        print("Solo enteros."); continue
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")
    resp = input("¿Otra tabla? (s/n): ")
    if not resp.lower().startswith("s"):
        break