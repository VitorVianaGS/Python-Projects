from math import sin, cos, tan, radians

an = float(input('Digite o ângulo: '))

print(f'O seno de {an} é {sin(radians(an)):.2f}')
print(f'O cosseno de {an} é {cos(radians(an)):.2f}')
print(f'A tangente de {an} é {tan(radians(an)):.2f}')
