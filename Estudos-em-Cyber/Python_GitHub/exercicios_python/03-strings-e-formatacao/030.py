cpf = input("Digite seu CPF nesse formato (12345678940): ")
parte1 = cpf[0:3:]
parte2 = cpf[3:6:]
parte3 = cpf[6:9]
parte4 = cpf[9:12]

if len(cpf) == 11:
    print(f"A forma corrigida do seu CPF ficou nesse formato: {parte1}.{parte2}.{parte3}-{parte4}")
else:
    print("O CPF foi escrito incorretamente.")
