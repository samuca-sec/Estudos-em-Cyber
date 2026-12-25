tipo = input("Digite o tipo de temperatura (C) (F): ")
valor = float(input("Digite a quantidade dela: "))
valor_c = valor * 1.8 + 32
valor_f = (valor - 32) / 1.8

if tipo.upper() == "C":
    print(f'A temperatura convertida para fahrenheit ficou assim: {valor_c:.1f}')
elif tipo.upper() == "F":
    print(f'A temperatura convertida para celsius ficou assim: {valor_f:.1f}')    
else:
    print("O valor digitado é inválido.")