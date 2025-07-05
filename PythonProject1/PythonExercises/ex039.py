# Faça um programa que leia a ano de nascimento de um jovem e informe, de acordo com sua idade:

# - Se ele ainda vai se alistar ao serviço militar.
# - Se é a hora de se alistar.
# - Se ja passou o tempo do alistamento.

# Seu programa tambem deve mostrar o tempo que falta ou ja passou para se alistar.

ano = int(input('Digite seu ano de nascimento: '))
alistamento = 2025 - ano

if alistamento < 18:
    print(f'Ainda vai se alistar. Faltam {18 - alistamento} ano(s) para você se alistar')

elif alistamento == 18:
    print(f'Já está na hora de se alistar!')

elif alistamento > 18:
    print(f'Já passou da hora de se alistar. Passaram {alistamento - 18} ano(s)!')
