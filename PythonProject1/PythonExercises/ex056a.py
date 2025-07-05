# Resolução

somaidade = 0
mediaidade = 0
maioridadehomem = 0
nomevelho = ''
totmulher20 = 0

for p in range(1, 5):
    print(f'---- {p} ----')
    nome = str(input(f'Nome da {p} pessoa: '))
    idade = int(input(f'Idade da {p} pessoa: '))
    sexo = str(input(f'Sexo da {p} pessoa (M/F): '))
    somaidade += idade
    if p == 1 and sexo in 'Mm':
        maioridadehomem = idade
        nomevelho = nome
    if sexo in 'Mm' and idade > maioridadehomem:
        maioridadehomem = idade
        nomevelho = nome
    if sexo in 'Ff' and idade < 20:
        totmulher20 += 1

mediaidade = somaidade / 4
print(f'A média de idade do grupo é de {mediaidade} anos')
print(f'O homem mais velho tem {maioridadehomem} anos e se chama {nomevelho}')
print(f'E apenas {totmulher20} mulheres tem menos de 20 anos')
