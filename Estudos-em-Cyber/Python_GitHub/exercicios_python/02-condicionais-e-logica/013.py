a = int(input("Digite um número: "))
b = int(input("Digite um número: "))
c =int(input("Digite um número: "))

if a < b + c and b < a + c and c < a + b:
    print("É possível fazer o triângulo.")
else:
    print("Não é posspivel fazer o triângulo.")