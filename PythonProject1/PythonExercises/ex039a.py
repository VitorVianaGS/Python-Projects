# tentativa 2

from datetime import date

ano = date.today().year
nasc = int(input('Ano de nascimento: '))
alistamento = ano - nasc

print(f'Você nasceu em {nasc} portanto em {ano} você tem {alistamento} anos!')

if alistamento == 18:

    print(f'Está na hora de se alistar!')

elif alistamento > 18:

    print(f'Já se passaram da hora de se alistar {alistamento - 18} anos!')

    tempo = nasc + 18
    print(f'Seu ano de alistamento foi {tempo}')

else:

    print(f'Ainda não está na hora de se alistar! Ainda faltam {18 - alistamento} anos!')

    tempo = nasc + 18
    print(f'Seu ano de alistamento será em {tempo}')
