# Melhore o DESAFIO 061, perguntando para o usuário se ele quer mostrar mais alguns termos.
# O programa encerra quando ele disser que quer mostrar 0 termos.

primeiro = int(input('Primeiro Termo: '))
razao = int(input('Razão: '))
termo = primeiro
cont = 0
play = 1
dez = 10

if play > 0:
    while cont <= dez + play:
        print(f'{termo} → ', end='')
        termo += razao
        cont +=1
        print('Pausa...')
        if cont == dez:
            play = int(input('Mais quantos?'))