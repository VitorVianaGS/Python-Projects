# Crie um jogo de pedra, papel ou tesoura(Jokenpô). Você deverá jogar contra o computador.
# Você ira sempre escolher uma das opções: 1 - pedra, 2 - papel, 3 - tesoura.
import random


# O computador irá sempre sortear um número de 1 até 3 para jogar.

# Armazene todos os dados em uma lista e, no final, apresente o vencedor.

# Encerre o programa ao digitar zero.

def vencedor(jogador1, jogador2):
    global v1, v2, empate
    if jogador1 == 1: # Pedra
        if jogador2 == 1:
            empate += 1
        elif jogador2 == 2:
            v2 += 1
        elif jogador2 == 3:
            v1 += 1
    elif jogador1 == 2: # Papel
        if jogador2 == 1:
            v1 += 1
        elif jogador2 == 2:
            empate += 1
        elif jogador2 == 3:
            v2 += 1
    elif jogador1 == 3: # Tesoura
        if jogador2 == 1:
            v2 += 1
        elif jogador2 == 2:
            v1 += 1
        elif jogador2 == 3:
            empate += 1

    resultados = [v1, v2, empate]
    return resultados

def valida_int(pergunta,min,max):
    x = int(input(pergunta))
    while x < min or x > max:
        x = int(input(pergunta))
    else:
        return x


# Programa principal
print('*-' * 20)
print('JOKENPÔ')
print('*-' * 20)
print('[1] Pedra\n'
      '[2] Papel\n'
      '[3] Tesoura')

jogadas = []
resultado = []
v1 = 0
v2 = 0
empate = 0

while True:

    j1 = valida_int('Digite sua escolha: ',0 ,3)
    if not j1: # Se j1 for falsey, e zero conta como falsey...
            break

    j2 = random.randint(1, 3)

    jogadas.append([j1, j2])
    resultado = vencedor(j1, j2)

for jogada in jogadas:
    for dado in jogada:
        print(dado, end=' ')
    print()
print(f'Número de vitórias do jogador 1: {resultado[0]}')
print(f'Número de vitórias do jogador 2: {resultado[1]}')
print(f'Número de empates: {resultado[2]}')