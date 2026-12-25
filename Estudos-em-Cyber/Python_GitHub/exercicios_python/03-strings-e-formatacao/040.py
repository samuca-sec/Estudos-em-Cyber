nome = input("Digite seu nome completo: ")
iniciais = ""

for palavra in nome.split():
    letra = palavra[0].upper()
    iniciais = iniciais + letra + "."

print(iniciais)