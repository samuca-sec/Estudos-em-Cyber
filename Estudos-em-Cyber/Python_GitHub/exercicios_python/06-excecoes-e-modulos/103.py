try:
    num1 = float(input("Digite um número: "))
    num2 = float(input("Digite mais um número: "))
    if num1 > num2:
        print(f"O {num1} é maior que {num2}")
    elif num2 > num1:
        print(f"O {num2} é maior que {num1}")
    else:
        print(f"Ambos números tem o mesmo valor!")

except ValueError:
    print("Digite um valor válido: ")