senha_dig = input("Digite a senha: ")
senha = "calabreso64"
acumulador = 0

while senha_dig != senha:
    acumulador += 1
    senha_dig = input("Senha incorreta! Digite novamente: ")

print(f"Senha correta! Você tentou {acumulador} vezes.")