# Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem:
# - O primeiro valor é maior.
# - O Segundo valor é maior.
# - Não existe valor maior, os dois são iguais.

valor_1 = int(input('Digite um número: '))
valor_2 = int(input('Digite outro número: '))

if valor_1 > valor_2:
    print(f'{valor_1} é o maior\n'
          f'{valor_2} é o menor')
elif valor_2 > valor_1:
    print(f'{valor_2} é o maior\n'
          f'{valor_1} é o menor')
else:
    print('Não há maior ou menor os números são iguais')

# Mesmo método, porém mais elaborado ;)
