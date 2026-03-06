correo = input("Ingresa tu correo: ")

pos_arroba = correo.find("@")
es_valido = True
motivo = ""

if pos_arroba <= 0:
    es_valido = False; motivo = "Falta '@' o está mal ubicado."
else:
    parte_dominio = correo[pos_arroba + 1:]
    pos_punto = parte_dominio.find(".")
    if pos_punto <= 0 or pos_punto == len(parte_dominio) - 1:
        es_valido = False; motivo = "El punto '.' está ausente o mal ubicado."

if es_valido:
    print(f"✓ Correo válido: {correo}")
else:
    print(f"✗ Correo inválido: {motivo}")