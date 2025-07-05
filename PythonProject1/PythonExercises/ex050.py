# Desenvolva um programa que leia 6 números inteiros e mostre a soma apenas daqueles que forem pares.
# Se o valor digitado for ímpar, desconsidere-o.

n1 = int(input('Digite um número: '))
n2 = int(input('Digite um número: '))
n3 = int(input('Digite um número: '))
n4 = int(input('Digite um número: '))
n5 = int(input('Digite um número: '))
n6 = int(input('Digite um número: '))

total = n1, n2, n3, n4, n5, n6
par = 0
qtd = 0

for num in total:
    if num % 2 == 0:
        par += num
        qtd += 1
print(f'A soma dos {qtd} números pares foi {par}')

# Funciona... mas não é o ideal