# Faça um programa que leia um ângulo qualquer e mostre na tela o valor
# do sêno, cosseno e tangente desse ângulo.

import math
# Ou tambem "from math import sin, cos, tan, radians

an = float(input('Digite um ângulo: '))

print(f'O seno de {an} é {math.sin(math.radians(an)):.2f}')
print(f'O cosseno de {an} é {math.cos(math.radians(an)):.2f}')
print(f'A tangente de {an} é {math.tan(math.radians(an)):.2f}')
# Nesse caso é preciso converter de graus para radianos utilisando a função '.radians'