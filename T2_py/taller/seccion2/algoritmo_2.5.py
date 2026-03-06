descuentos = {"A": 0.20, "B": 0.15, "C": 0.10}

cat   = input("Categoría (A/B/C/otra): ").upper()
precio = float(input("Precio original: $"))

pct    = descuentos.get(cat, 0)
ahorro = precio * pct
total  = precio - ahorro

if pct == 0:
    print("Sin descuento.")
else:
    print(f"Descuento {pct*100:.0f}%: ahorras ${ahorro:.2f}")
print(f"Total a pagar: ${total:.2f}")