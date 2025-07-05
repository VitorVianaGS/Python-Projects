# Refaça o DESAFIO 051, lendo o primeiro termo e a razão de uma PA,
# mostrando os 10 primeiros termos da progressão usando a estrutura while.

print('-_' * 20)
print('Gerador de termo')
print('-_' * 20)

primeiro = int(input('Digite o primeiro termo da razão: '))
razao = int(input('Digite a razão: '))
termo = primeiro
cont = 1

print('-_' * 20)

while cont <= 10:
    print(termo, '→', end=' ')
    termo += razao
    cont += 1
print('Fim')
