usuario = input("Digite seu nome de usuário: ")
senha = input("Digite sua senha: ")

tem_tamanho = len(senha) >= 8
tem_especial = "@" in senha or "#" in senha
diferente_do_usuario = senha.lower() != usuario.lower()

if tem_tamanho and tem_especial and diferente_do_usuario:
    print("Senha forte")
else:
    print("Senha fraca")
