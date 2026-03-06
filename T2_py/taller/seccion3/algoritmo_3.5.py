numeros = []
for i in range(10):
    n = int(input(f"Número {i+1}: "))
    numeros.append(n)

unicos = []
for n in numeros:
    if n not in unicos:
        unicos.append(n)

print("Original: ", numeros)
print("Sin duplicados:", unicos)