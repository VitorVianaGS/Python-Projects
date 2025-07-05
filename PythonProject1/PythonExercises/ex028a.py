# Resolucão

from random import randint

computador = randint(1, 5)
print('-=-' * 20)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=-' * 20)

jogador = int(input('Em que número estou pensando? '))

if computador == jogador:
    print('PARABÉNS, você acertou!')
else:
    print(f'GANHEI, pensei no numero {computador} e não no {jogador}!')
