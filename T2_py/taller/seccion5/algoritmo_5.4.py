def es_palindromo(texto):
    # Limpia: solo letras/dígitos en minúscula
    limpio = "".join(c.lower() for c in texto
                      if c.isalnum())
    return limpio == limpio[::-1]

texto = input("Texto: ")
if es_palindromo(texto):
    print(f"✓ '{texto}' ES palíndromo.")
else:
    print(f"✗ '{texto}' NO es palíndromo.")