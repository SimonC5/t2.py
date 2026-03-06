import sys

while True:
    print("\n1) Saludar  2) Despedirse  3) Salir", flush=True)
    op = input("Elige: ").strip()

    if op == "1":
        print("¡Hola! Bienvenido.", flush=True)
    elif op == "2":
        print("¡Hasta luego!", flush=True)
    elif op == "3":
        print("Saliendo...", flush=True)
        break
    else:
        print("Opción no válida.", flush=True)