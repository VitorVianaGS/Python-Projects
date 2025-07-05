# Resolução

from datetime import date
atual = date.today().year

totmaior = 0
totmenor = 0

for pess in range(1, 8):
    nasc = int(input(f'Em que ano a {pess}ª pessoa nasceu? '))
    idade = atual - nasc
    if idade <= 21:
        totmenor += 1
    else:
        totmaior += 1
print(f'Ao todo tivemos {totmenor} pessoas menores de idade')
print(f'E tambem tivemos {totmaior} pessoas maiores de idade')
