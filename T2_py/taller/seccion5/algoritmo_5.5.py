def factorial(n):
    if n < 0:
        raise ValueError("No hay factorial de negativos.")
    if n == 0 or n == 1:
        return 1          # Caso base
    return n * factorial(n - 1)  # Llamada recursiva

try:
    n = int(input("Número entero: "))
    print(f"{n}! = {factorial(n)}")
except (ValueError, RecursionError) as e:
    print(f"Error: {e}")