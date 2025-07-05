# Crie um programa que leia quanto dinheiro uma
# pessoa tem na carteira, e mostre quantos dólares
# ela pode comprar.

# Considere US$1,00 = R$3,27

reais = float(input('Quantos reais você têm? R$'))
dolar = reais / 3.27

print(f'Com R${reais} você consegue comprar US${dolar:.2f} dólares!')