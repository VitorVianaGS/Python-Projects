# Faça um programa que leia um número qualquer e mostre o seu fatorial.
# Exemplo: 5! = 5 x 4 x 3 x 2 x 1 = 120

n = int(input('Digite o número para calcular seu fatorial: '))
c = n
f = 1

print(f'Calculando {n}! = ', end='')

while c > 0:

    print(f'{c}', end='')
    print(f' x ' if c > 1 else ' = ', end='')

    f *= c
    c -= 1

print(f'{f}')

# Falhei miseravelmente, mas aprendi

# f *= c (ou f = f * c) significa que f vai receber o valor dessa multiplicação
# o que no exemplo significa que no primeiro loop f vale 1 (1 *= 5),
# no segundo vale 5 (5 *= 4),
# no terceiro vale 20 (20 *= 3),
# no querto vale 120 (120 *= 2) e por fim
# no quinto 120 * 1 = 120 e o contador sendo maior que 0 encerra o loop.
