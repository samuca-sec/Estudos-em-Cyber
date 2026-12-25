try:
    idade = int(input("Digite sua idade: "))
    if idade < 0:
        print("A sua idade não pode ser menor que 0!")
    else:
        print(F"Sua idade é essa: {idade}")

except ValueError:
    print("DIGITE UM VALOR VÁLIDO")
