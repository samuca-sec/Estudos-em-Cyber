# O programa pede ao usuário digitar um número inteiro, depois converte o tipo de variável para Float e String. Printando ambas.

num = int(input("Digite um número inteiro: "))
print(type(num))

num = float(num)
print(type(num))

num = str(num)
print(type(num))