# Escreva um algoritmo que leia um nome e uma idade, caso o nome digitado
# seja vinicius, escreva isso na tela. Caso o usoário qualquer outro nome
# verifique sua idade. Se for menor que 18 anos, informe que é de menor. Se
# for maior que 100 anos, informe que essa pessoa possivelmente não existe.

usr = input('Qual é seu nome? ')
idade = int(input('Qual é sua idade? '))

if usr == 'vinicius':
    print('Olá vinicius')
elif idade <= 18:
    print('Você não é o vinicius, e é menor de idade!')
elif idade >= 100:
    print('Diferente de você, o vinicius não é imortal!')
