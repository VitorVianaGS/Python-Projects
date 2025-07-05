# Faça um programa que leia um ano qualquer e diga se ele é bissesto ou não.

from datetime import date
ano = int(input('Digite um ano qualquer!: '))

if ano == 0:
    ano = date.today().year

if ano % 4 == 0:
    if ano % 100 == 0:
        if ano % 400 == 0:
            print(f'O ano {ano} é bissesto!')
        else:
            print(f'O ano {ano} não é bissesto!')
    else:
        print(f'O ano {ano} é bissesto')
else:
    print(f'O ano {ano} não é bissesto')

# Feito com gpt1