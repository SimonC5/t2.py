N = int(input("Hasta qué número: "))
pares = []
for i in range(1, N + 1):
    if i % 2 == 0:
        pares.append(i)
print("Pares:", pares)