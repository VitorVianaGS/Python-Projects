# Escreva um algoritmo que crie uma tupla com 10 palavras.
# Encontre dentro dessa tupla as vogais de cada palavra.
# Faça um print na tela com o nome da palavra e suas respectivas vogais.

tup = ('ana', 'bia', 'bob', 'pedro', 'davi')


for tup in tup:
    print(f'\nPalavra: {tup.upper()}. Vogais: ')
    for vog in tup:
        if vog.lower() in 'aeiou':
            print(vog.upper(), end=' ')

