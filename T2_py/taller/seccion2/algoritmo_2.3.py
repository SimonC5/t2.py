while True:
    print("\n1)+  2)-  3)*  4)/  5)Salir")
    op = input("Operación: ")
    if op == "5": break
    if op not in ["1","2","3","4"]:
        print("Opción inválida"); continue
    try:
        a = float(input("Num 1: "))
        b = float(input("Num 2: "))
    except ValueError:
        print("Número inválido"); continue
    if   op=="1": print(f"= {a+b}")
    elif op=="2": print(f"= {a-b}")
    elif op=="3": print(f"= {a*b}")
    elif op=="4":
        if b==0: print("No se divide entre 0")
        else: print(f"= {a/b}")