# Desenvolva um programa que leia um primeiro termo e a razão de uma PA(progressão aritmética).
# No final, mostre os 10 primeiros termos dessa progressão.

pt = int(input('Digite o Primeiro termo: '))
ra = int(input('Digite a razão: '))

for i in range(10):  # Quantidade de vezes que o loop vai acontecer
    cont = pt + i * ra  # Lembrando que na ordem de operadores aritméticos multiplicação vem na frente
    print(cont, end=' → ') # alt 26 faz a flecha →

print('Acabou')

# fiz com GPT ☻ (← alt 2)