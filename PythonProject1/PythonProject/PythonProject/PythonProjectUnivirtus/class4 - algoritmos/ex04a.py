# versão do professor

total = 0
dinheiro = 0
ac_idades = 0

while True:
    idade = int(input('Qual a sua idade: '))
    if idade == 0:
        break

    total += 1
    ac_idades += idade
    if idade < 3:
        ingresso = 0
    else:
        if idade > 12:
            ingresso = 30
        else:
            ingresso = 15

if total > 0:
    media = ac_idades / total
    print(f'Total de pessoas: {total}')
    print(f'Total arrecadado: {dinheiro}')
    print(f'Média de idades: {media}')