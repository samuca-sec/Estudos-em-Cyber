idade = int(input("Qual a sua idade?: "))
acompanhado = input("Você está acompanhado? (s) (n): ")

if idade >= 18 or acompanhado.lower() == "s":
    print("Pode entrar!")
else:
    print("Você não pode entrar!")
