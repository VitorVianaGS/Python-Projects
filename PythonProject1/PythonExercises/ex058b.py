# Resolução comentada

from random import randint  # Importa a função randint para gerar um número aleatório

# O computador escolhe um número aleatório entre 0 e 10
computador = randint(0, 10)

# Mensagem inicial para o jogador
print(f'Sou seu computador...\n'
      f'Acabei de pensar em um número entre 0 e 10.\n'
      f'Será que você consegue adivinhar qual foi?')

# Variáveis iniciais
acertou = False  # Indica se o jogador acertou ou não (começa como False)
palpites = 0  # Conta o número de tentativas do jogador

# Loop que continua até o jogador acertar
while not acertou:  # Enquanto 'acertou' for False, o loop continua rodando
    jogador = int(input('Qual é seu palpite? '))  # Jogador faz um palpite
    palpites += 1  # Incrementa o número de tentativas

    if jogador == computador:  # Se o palpite for correto:
        acertou = True  # Muda para True, encerrando o loop
    else:
        if jogador < computador:  # Se o palpite for menor que o número secreto:
            print('Mais... Tente mais uma vez!')  # Dá uma dica para tentar um número maior
        else:  # Se o palpite for maior que o número secreto:
            print('Menos... Tente mais uma vez!')  # Dá uma dica para tentar um número menor

# Mensagem final quando o jogador acerta
print(f'Acertou com {palpites} tentativas! Parabéns!')
