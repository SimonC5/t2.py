try:
    nota = float(input("Nota (0-100): "))
    if not (0 <= nota <= 100):
        print("Nota fuera de rango.")
    elif nota >= 90: print("Letra: A (Excelente)")
    elif nota >= 80: print("Letra: B (Bueno)")
    elif nota >= 70: print("Letra: C (Regular)")
    elif nota >= 60: print("Letra: D (Deficiente)")
    else:             print("Letra: F (Reprobado)")
except ValueError:
    print("Ingresa un número.")