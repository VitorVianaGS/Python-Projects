# Faça um programa que faça o computador "pensar" em um número inteiro entre 0 e 5 e peça para o usoário
# para tentar descobrir qual foi o número escolhido pelo computador.
# O programa deverá escrever na tela se o usoário venceu ou perdeu.
from random import randint

numero = int(input('Digite um número entre 0 e 5: '))
n = randint(0, 5)

if numero == n:
    print('Você acertou!')
else:
    print('Você errou!')

# Funciona perfeitamente o do professor é igual só esta mais bonito.