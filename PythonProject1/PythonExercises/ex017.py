# Faça um programa que leia o comprimento do cateto oposto e do
# cateto adjacente de um triangulo retângulo, calcule e mostre
# o comprimento da hipotenusa.
from math import sqrt

co = float(input('Digite o cateto oposto: '))
ca = float(input('Digite o cateto adjacente: '))
h = sqrt((co ** 2) + (ca ** 2))

print(f'A soma da raiz do cateto oposto {co} e do cateto adjacente {ca}\nresulta no comprimento da hipotenusa {h:.2f}!')

# a SOMA dos QUADRADOS dos CATETOS
