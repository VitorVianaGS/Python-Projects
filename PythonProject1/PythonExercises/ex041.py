# A confederação nacional de natação precisa de um programa que leia o ano de nascimento de um atleta
# e mostre sua categoria, de acordo com a sua idade:

# Até 9 anos: Mirim
# Até 14 anos: Infantil
# Até 19 anos: Júnior
# Até 25 anos: Senior
# Acima: Master

from datetime import date

nasc = int(input('Ano de nascimento: '))
ano = date.today().year
idade = ano - nasc

if idade <= 9:
    print(f'O atleta tem {idade} anos\n'
          f'Classificação: Mirim')

elif idade <= 14:
    print(f'O atleta tem {idade} anos\n'
          f'Classificação: Infantil')

elif idade <= 19:
    print(f'O atleta tem {idade} anos\n'
          f'Classificação: Júnior')

elif idade == 25:
    print(f'O atleta tem {idade} anos\n'
          f'Classificação: Sênior')

else:
    print(f'O atleta tem {idade} anos\n'
          f'Classificação: Master')
