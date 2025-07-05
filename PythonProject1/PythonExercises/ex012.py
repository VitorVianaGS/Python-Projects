# Faça um algoritmo que leia o preço de um produto
# e mostre seu novo preço, com 5% de desconto.

valor = float(input('Qual é o valor? R$'))
desconto = valor - (valor * 5 / 100)
# desconto = valor * (1-5/100) # minha tentativa

print(f'O valor de R${valor:.2f} com 5% de desconto é R${desconto:.2f}')
