senha = input("Digite uma senha: ")
tem_tamanho = len(senha) >= 8
forte = '#' in senha  or  '@' in senha

while not tem_tamanho or not forte:
    if not tem_tamanho:
        print("Sua senha é muito curta!")

    if not forte:
        print("Sua senha é muito fraca!")

    senha = input("Digite uma senha: ")
    tem_tamanho = len(senha) >= 8
    forte = '#' in senha  or  '@' in senha

print("Senha Forte!")