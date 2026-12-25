peso = float(input("Digite o seu peso: "))
altura = float(input("Agora digite sua altura: "))
imc = peso / pow(altura, 2)

if imc > 50 or imc < 0:
    print("Seu peso ou altura é inválido ou é muito alto!")
elif imc <= 18.5:
    print(f"Você está abaixo do peso! Seu IMC é esse: {imc:.2f}")
elif imc <= 24.9:
    print(f"Seu peso está normal! Seu IMC é esse: {imc:.2f}")
elif imc <= 29.9:
    print(f"Você está sobrepeso! Seu IMC é esse: {imc:.2f}")
else:
    print(f"Você é obeso! Seu IMC é esse: {imc:.2f}")