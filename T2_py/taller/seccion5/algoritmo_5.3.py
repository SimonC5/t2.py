def sumar(a, b):    return a + b
def restar(a, b):   return a - b
def multiplicar(a, b): return a * b
def dividir(a, b):
    if b == 0: return "Error: div/0"
    return a / b

ops = {"1": sumar, "2": restar, "3": multiplicar, "4": dividir}

op = input("1)+ 2)- 3)* 4)/ : ")
a  = float(input("Num 1: "))
b  = float(input("Num 2: "))

if op in ops:
    print("Resultado:", ops[op](a, b))
else:
    print("Opción inválida.")