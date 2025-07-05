# Melhore o jogo do DESAFIO 028 onde o computador vai "pensar" em um número entre 0 e 10.
# Só que agora o jogador vai tentar adivinhar até acertar,
# mostrando no final quantos palpites foram necessários para vencer.

from random import randint

print(f'Sou seu computador...\n'
      f'Acabei de pensar em um numero entre 0 e 10.\n'
      f'Será que você consegue advinhar qual foi?')

computador = randint(0, 10)            # Numero que o computador escolheu
player = int(input('Qual é seu palpite? '))  # Numero que o jogador escolheu
contador = 1

while player != computador: # Meu unico erro foi usar not in ao invés de !=
    contador += 1
    if computador > player:
        player = int(input('Mais! Tente novamente: '))
    if computador < player:
        player = int(input('Menos! Tente novamente: '))

print(f'Acertou!!! E só precisou de {contador} tentativas')

# Lembrete not in só funciona para listas e strings.
# Precisei do gpt para saber isso.
# De resto o código foi de boa.
