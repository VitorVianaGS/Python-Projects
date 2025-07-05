# Faça um programa que leia um número inteiro e diga se ele é ou não um número primo.
# 2, 3, 5, 7, 11, 13, 17, 19, 23, 29...

num = int(input('Digite um valor: '))
tot = 0

for c in range(1, num + 1): # + 1 por que no laço for o último numero é descartado
    if num % c == 0: # Se o número for divisivél pelo contador...
        print(f'\033[33m', end='')
        tot += 1
    else:
       print(f'\033[31m', end='')
    print(c, ' ', end='')
print(f'\n\033[mO número {num} foi dividido {tot} vezes!')

if tot == 2:
    print('E por isso ele É PRIMO!')
else:
    print('E por isso ele NÃO É PRIMO!')

# Essa já é a resolução... tive dificuldade