# ---------- FUNÇÕES ---------- /- -/ -/ -/
def calcular_numeros(num):
    print(f"O dobro do número: {num * 2}")
    print(f"O triplo do número: {num * 3}")
    print(f"O quadrado do número: {num * num}")

try:
    num = int(input("Digite um número: "))
    calcular_numeros(num)
    
except ValueError:
    print("Digite um número Inteiro!")
