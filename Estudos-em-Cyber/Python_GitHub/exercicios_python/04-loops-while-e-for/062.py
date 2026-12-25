valor = int(input("Digite o valor do saque: "))

if valor <= 0 or valor % 10 != 0:
    print("Valor inválido! Digite um valor positivo e múltiplo de 10.")
else:
    restante = valor

    notas_100 = restante // 100
    restante = restante % 100

    notas_50 = restante // 50
    restante = restante % 50

    notas_20 = restante // 20
    restante = restante % 20

    notas_10 = restante // 10

    print(f"Notas de 100: {notas_100}")
    print(f"Notas de 50: {notas_50}")
    print(f"Notas de 20: {notas_20}")
    print(f"Notas de 10: {notas_10}")