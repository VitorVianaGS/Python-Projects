# Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com TODAS as letras maiúsculas.
# O nome com TODAS as letras minúsculas.
# Quantas LETRAS ao todo sem considerar espaços.
# Quantas letras tem o primeiro nome

from dataclasses import replace
from os.path import split

nome = str(input('Digite seu nome completo: '))

qtd = len(nome.replace(' ',''))
pn = len(nome.split()[0])

print(f'Com letras maiusculas: {nome.upper()}\n'
      f'Com letras minúsculas: {nome.lower()}\n'
      f'Tem ao todo {qtd} letras (sem espaços!)\n'
      f'O primeiro nome tem {pn} letras!')