# Crie um programa que leia um número real qualquer pelo teclado
# e mostre na tela sua porção inteira
# Exemplo:
# Digite um numero: 6.127
# O número 6.127 tem a parte inteira 6

from math import floor

n = float(input('Digite um numero real: '))
print(f'O número {n} tem a parte inteira {floor(n)}')
