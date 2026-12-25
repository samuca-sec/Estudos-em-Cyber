# O tipo de coleção usado foi uma Tupla. A tupla é um tipo de coleção ordenado mas imutável, então nada pode ser adicionado, removido ou modificado dela. Caso você tente, o programa irá dar esse erro: TypeError: 'tuple' object does not support item assignment.

dias = ("Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado")
dia_n = int(input("Digite um número de 1 a 7: "))

if dia_n > 7 or dia_n < 1 :
    print("O valor não pode ser inserido se for menor que 0 ou maior que 7")
else:
    print(f"O dia é: {dias[dia_n - 1]}")