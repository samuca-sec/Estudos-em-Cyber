total = 0

for n in range(1, 101):
    if n % 3 == 0:
        total += n

print(f"A soma dos múltiplos de 3 entre 1 e 100 é: {total}")