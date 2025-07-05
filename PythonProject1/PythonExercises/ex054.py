# Crie um programa que leia o ano de nascimento de 7 pessoas.
# No final mostre quantas pessoas já atingiram a maior idade e quantas não.

from datetime import datetime

p1 = int(input('Ano de nascimento da 1º pessoa: '))
p2 = int(input('Ano de nascimento da 2º pessoa: '))
p3 = int(input('Ano de nascimento da 3º pessoa: '))
p4 = int(input('Ano de nascimento da 4º pessoa: '))
p5 = int(input('Ano de nascimento da 5º pessoa: '))
p6 = int(input('Ano de nascimento da 6º pessoa: '))
p7 = int(input('Ano de nascimento da 7º pessoa: '))

todas = p1, p2, p3, p4, p5, p6, p7
anoatual = datetime.today().year

maior = 0
menor = 0

for nascimento in todas:
  idade = anoatual - nascimento
  if idade <= 18:
      print('\033[33m')
      menor += 1
  else:
      print('\033[31m')
      maior += 1
print(todas, end=' ')
print(f'\n{maior} pessoas já são de maior, e {menor} pessoas são de menor')

