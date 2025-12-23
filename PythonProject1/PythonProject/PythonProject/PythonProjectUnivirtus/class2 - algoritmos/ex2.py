# Escreva um programa que pergunte a quantidade de km percorridos por
# um carro alugado pelo usoário, assim como a quantidade de dias pelos
# quais o carro foi alugado. Calcule o preço a pagar, sabendo que o carro
# custa R$ 60 por dia e R$ 0,15 por km rodado.

dias = int(input('Quantos dias ficou com o carro? '))
km = int(input('Quantos km foram rodados? '))

total = (dias * 60) + (km * 0.15)

print(f'Você rodou por {km} km, no período de {dias} dias!')
print(f'O total a pagar é R${total:.2f}.')