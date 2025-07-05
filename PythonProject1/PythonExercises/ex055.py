# Faça um programa que leia o peso de 5 pessoas. No final, mostre qual foi o maior e o menor peso lidos.

pesomax = 0
pesomin = 0

for p in range(1, 6):
    peso = float(input(f'Qual é o peso da {p}ª pessoa? KG'))
    if p == 1:
        pesomax = peso
        pesomin = peso
    else:
        if peso > pesomax:
            pesomax = peso
        if peso < pesomin:
            pesomin = peso
print(f'O maior peso lido foi {pesomax}KG e o menor foi {pesomin}KG')

# Corrigido