# Resolução

from datetime import date

nasc = int(input('Ano de nascimento: '))
ano = date.today().year
idade = ano - nasc

print(f'O atleta tem {idade} anos') # o que se repete em tudo pode ser colocado fora

if idade <= 9:
    print(f'Classificação: Mirim')

elif idade <= 14:
    print(f'Classificação: Infantil')

elif idade <= 19:
    print(f'Classificação: Júnior')

elif idade == 25:
    print(f'Classificação: Sênior')

else:
    print(f'Classificação: Master')
