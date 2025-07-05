# Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas.
# No final do programa mostre:
# - A média de idade do grupo.
# - Qual é o nome do homem mais velho.
# - Quantas mulheres tem menos de 20 anos

idademedia = 0
idaderesult = 0
homvelid = 0
homvelnom = ''
mulherjov = 0

for dados in range(1, 5):
    nome = str(input(f'Nome da {dados}ª pessoa: '))
    idade = int(input(f'Idade da {dados}ª pessoa: '))
    sexo = input(f'Qual o sexo da {dados}ª pessoa (m/f): ')
    if dados == 1:
        idademedia = idade
    else:
        idademedia += idade
        idaderesult = idademedia / 4
    if sexo == 'm' and idade > homvelid:
        homvelnom = nome
        homvelid = idade
    if sexo == 'f' and idade < 20:
        mulherjov += 1
print(f'A média de idade do grupo é de {idaderesult:.2f} anos.')
print(f'O homem mais velho se chama {homvelnom} e tem {homvelid} anos')
print(f'E {mulherjov} mulheres tem menos de 20 anos')

# Fiz sozinho
# Orgulhoso
