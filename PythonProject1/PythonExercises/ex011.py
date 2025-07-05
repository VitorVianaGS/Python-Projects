# Faça um programa que leia a largura e a altura de
# uma parede em metros, calcule sua area e a quantidade
# de tinta necessaria para pinta-la, sabendo que cada litro
# de tinta pinta uma area de 2m²

largura = float(input('Digite a largura: '))
altura = float(input('Digite a altura: '))
area = largura * altura
tinta = area / 2

print(f'A parede é de {largura}m x {altura}m sendo sua area {area} metros²\nentão precisará de {tinta} litros de tinta.')