# Melhore o DESAFIO 061, perguntando para o usuário se ele quer mostrar mais alguns termos.
# O programa encerra quando ele disser que quer mostrar 0 termos.

print('-_' * 20)
print('Gerador de termo')
print('-_' * 20)

primeiro = int(input('Digite o primeiro termo da razão: '))
razao = int(input('Digite a razão: '))
termo = primeiro # Para não alterar o valor original.
cont = 1 # caso seja 0 ele contará os 11 primeiros termos.
total = 0
mais = 10 # primeiros termos exibidos.

print('-_' * 20)
while mais != 0: # 10 primeiros termos, comando de encerramento 0.
    total += mais # acrescenta o valor de 'mais' ao total.
    while cont <= total:
        print(termo, '→', end=' ')
        termo += razao
        cont += 1
    print('Pausa')
    mais = int(input('Quantos termos você quer mostrar a mais?'))
print(f'Progressão finalizada com {total} termos mostrados')