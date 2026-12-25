num = int(input("digite um número: "))
a = 1
b = 1

for i in range(num):
    print(a)
    novo = a + b
    a = b
    b = novo
    