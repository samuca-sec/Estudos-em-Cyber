num = int(input("Digite um número: "))
acumulador = 0
acumulador_digito = 0

while num != 0:
    acumulador += num
    if num != 0:
        acumulador_digito += 1
    else:
        acumulador_digito += 0
    num = int(input("Digite outro número (ou 0 para sair):"))

print(f"A soma dos números digitados é: {acumulador}")
print(f"Você digitou {acumulador_digito} números diferentes de 0.")