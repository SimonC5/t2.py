try:
    a = float(input("Número 1: "))
    b = float(input("Número 2: "))
    op = input("Operación (+, -, *, /): ")
    resultado = None

    if op == "+":
        resultado = a + b
    elif op == "-":
        resultado = a - b
    elif op == "*":
        resultado = a * b
    elif op == "/":
        if b == 0:
            print("Error: no se puede dividir entre cero.")
        else:
            resultado = a / b
    else:
        print("Operación no válida.")

    if resultado is not None:
        print(f"Resultado: {resultado}")

except ValueError:
    print("Ingresa números válidos.")