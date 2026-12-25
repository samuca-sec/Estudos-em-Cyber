num_secreto = 7
resposta = int(input("Digite um palpite: "))
tentativas = 1

while resposta != num_secreto:
    tentativas = tentativas + 1
    if resposta < num_secreto:
        resposta = int(input("Errado! Digite um número maior: "))
    else:
        resposta = int(input("Errado! Digite um número menor: "))

if tentativas == 1:
    print("Você acertou de primeira! Você viu no código né?")
else:
    print(f"Parabéns! Você acertou em {tentativas} tentativas!")