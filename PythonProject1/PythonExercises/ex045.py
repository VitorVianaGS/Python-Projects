# Crie um programa que faça o computador jogar jokenpô com você.
import random

print(f'{' JOKENPÔ ':=^20}')

jogador = int(input('''
[ 1 ] Pedra
[ 2 ] Papel
[ 3 ] Tesoura

Qual a sua escolha? '''))

computador = random.randint(1,3)
opcoes = {1: 'Pedra', 2: 'Papel', 3: 'Tesoura'} # como criar essa lista foi com gpt

if computador == jogador:
    print('Empate')
elif jogador == 1 and computador == 3:
    print('Você venceu!')
elif jogador == 2 and computador == 1:
    print('Você venceu!')
elif jogador == 3 and computador == 2:
    print('Você venceu!')
else:
    print('Você perdeu!')

print(f'Jogador jogou {opcoes[jogador]}\n'   # Como chamar um item da lista foi com gpt
      f'Computador jogou {opcoes[computador]}')

# É humilde mas funciona