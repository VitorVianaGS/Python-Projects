# Correção

from random import choice

al1 = input('Primeiro Aluno: ')
al2 = input('Segundo Aluno: ')
al3 = input('Terceiro Aluno: ')
al4 = input('Quarto Aluno: ')
lista = [al1, al2, al3, al4] # ele utilizou chaves para criar uma lista
es = choice(lista) # e adicionou uma variavel para deixar essa lista aleatória

print(f'O aluno escolhido foi {es}!')
