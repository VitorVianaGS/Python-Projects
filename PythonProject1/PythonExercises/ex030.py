# Crie um programa que leia um número inteiro e mostre na tela se ele é par ou ímpar.

numero = int(input('Digite um numero: '))

if numero % 2 == 0:                           # O resto da divisão sendo 0 é par,
    print(f'O número {numero} é par!')      # caso contrario é ímpar.
else:
    print(f'O número {numero} é ímpar!')
