import math

try:
    num_user = input("Digite um número: ")
    
    try:
        num_user = int(num_user)
    except ValueError:
        num_user = float(num_user)

    print(f"A raiz quadrado do número digitado é: {math.sqrt(num_user)}")
    
    print(f"O número arredondado para cima fica: {math.ceil(num_user)}")
    print(f"O número arredondado para baixo fica: {math.floor(num_user)}")
    
    if type(num_user) == int and num_user >= 0:
        print(f'O fatorial do número é: {math.factorial(num_user)}')
    else:
        print("O número digitado não pode ter fatorial, pois é negativo ou float.")
    
    print(f"O valor absoluto do número é: {math.fabs(num_user)}")

except ValueError:
    print("Digite um valor válido!")