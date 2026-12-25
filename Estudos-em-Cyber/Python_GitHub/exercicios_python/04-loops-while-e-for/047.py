num = int(input("Digite um número: "))
digito = 0

while num != 0:
    digito += 1
    num //= 10

print(f"O número digitado possui {digito} dígitos.")