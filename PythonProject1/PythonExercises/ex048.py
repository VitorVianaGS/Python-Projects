# Faça um programa que calcule a soma entre todos os números ímpares que são multiplos de 3,
# e que se encontram no intervalo de 1 até 500.

soma = 0
qtd = 0

for ni in range(1, 501, 2): # Números ímpares
    if ni % 3 == 0: # Números multiplos de 3
        soma += ni # Essa linha é um somador
        qtd += 1 # Precisei do gpt nessa linha... Essa linha é um acumulador

print(f'A soma de todos os {qtd} valores é de {soma}')
