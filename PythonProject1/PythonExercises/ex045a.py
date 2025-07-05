# Resolucão

from random import randint
from time import sleep # Determina tempo antes de executar uma ação

itens = ('Pedra', 'Papel', 'Tesoura')
computador = randint(0,2)

print(f'{' JOKENPÔ ':=^20}')

jogador = int(input('''[ 0 ] Pedra
[ 1 ] Papel
[ 2 ] Tesoura
Qual a sua escolha? '''))

print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PÔ')

print('-=' * 11)
print(f'Jogador jogou {(itens[jogador])}')
print(f'Computador jogou {(itens[computador])}')
print('-=' * 11)

if computador == 0: # Jogou pedra
    if jogador == 0:
        print('EMPATE')
    elif jogador == 1:
        print('Jogador Vence')
    elif jogador == 2:
        print('Computador Vence')
    else:
        print('Jogada inválida')
elif computador == 1: # Jogou papel
    if jogador == 0:
        print('Computador Vence')
    elif jogador == 1:
        print('EMPATE')
    elif jogador == 2:
        print('Jogador Vence')
    else:
        print('Jogada Inválida')
elif computador == 2: # Jogou tesoura
    if jogador == 0:
        print('Jogador vence')
    elif jogador == 1:
        print('Computador Vence')
    elif jogador == 2:
        print('EMPATE')
    else:
        print('Jogada Inválida')
