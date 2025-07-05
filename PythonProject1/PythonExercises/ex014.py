# Escreva um programa que leia a temperatuara em ºC
# e converta exibindo em ºF

c = float(input('Digite a temperatura em graus ºC'))
f = ((9 * c) / 5) + 32
# f = 9 * c / 5 + 32 tambem funciona sem parênteses por conta da ordem de prescedência dos operadores
print(f'{c}ºC graus é equivalente a {f}ºF graus!')
