# Faça um programa que leia três números e diga qual é o maior e qual é o menor.

n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
n3 = int(input('Mais um número: '))
numeros = [n1, n2, n3]

print(f'O maior número é {max(numeros)}')
print(f'O menor número é {min(numeros)}')
