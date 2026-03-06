a = input("Lista A (sep. coma): ").split(",")
b = input("Lista B (sep. coma): ").split(",")
a = [x.strip() for x in a]
b = [x.strip() for x in b]

comunes  = [x for x in a if x in b]
solo_a   = [x for x in a if x not in b]
solo_b   = [x for x in b if x not in a]

print("Comunes:", comunes)
print("Solo en A:", solo_a)
print("Solo en B:", solo_b)