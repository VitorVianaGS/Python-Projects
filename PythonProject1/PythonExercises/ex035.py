# Desenvolva um programa que leia o comprimento de três retas e diga ao usoário se elas podem ou não formar um triângulo.

a = float(input('Digite o primeiro lado: '))
b = float(input('Digite o segundo lado: '))
c = float(input('Digite o terceiro lado:'))

if a + b > c and a + c > b and c + b > a:
    print(f'As retas PODEM formar um triângulo! ')
else:
    print('As retas NÃO podem formar um triângulo!')
