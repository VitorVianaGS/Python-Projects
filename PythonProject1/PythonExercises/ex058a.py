# Resolução

from random import randint
computador = randint(0, 10)
print(f'Sou seu computador...\n'
      f'Acabei de pensar em um numero entre 0 e 10.\n'
      f'Será que você consegue advinhar qual foi?')
acertou = False
palpites = 0
while not acertou:    # Enquanto 'acertou' for falso o loop continua, porque 'not acertou' é verdadeiro, e quando o jagador acerta vira false encerrando o loop.
    jogador = int(input('Qual é seu palpite? '))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... Tente mais uma vez!')
        else:
            print('Menos... Tente mais uma vez!')
print(f'Acertou com {palpites} tentativas! Parabéns!')
