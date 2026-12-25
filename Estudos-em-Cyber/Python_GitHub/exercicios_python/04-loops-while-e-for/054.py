num = int(input("Digite um número: "))
primo = True

if num < 2:
    primo = False
else:
    for d in range(2, num):
        if num % d == 0:
            primo = False
            break

if primo:
    print(f"O número {num} é primo.")
else:
    print(f"O número {num} não é primo.")