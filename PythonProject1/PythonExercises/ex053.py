# Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo. Desconsiderando os espaços.

#ex: apos a sopa
# a sacada da casa
# a torre da derrota
# o lobo ama o bolo
# anotaram a data da maratona

frase = str(input('Digite qualquer frase: ')).upper().replace(' ', '')
inv = frase[::-1]

if frase == inv:
    print('Portanto é um palíndromo')
else:
    print('Não é um palíndromo')
print(f'A frase {frase} invertida fica {inv} ')