primeiro = int(input('Termo: '))
razao = int(input('Razão: '))
termo = primeiro
total = 0
mais = 10
cont = 1

while mais != 0:
    total += mais
    while cont <= total:
        print(termo, '→', end=' ')
        cont += 1
        termo += razao
    print('Pausa...')
    mais = int(input('Quantos termos a mais? '))
print(f'Foi mostrado um total de {total} termos.')