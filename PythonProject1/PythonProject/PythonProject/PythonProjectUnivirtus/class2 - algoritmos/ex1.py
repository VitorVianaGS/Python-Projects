# Desenvolva um algoritmo que solicite ao usoário o preço
# de um produto e um percentual de desconto a ser aplicado
# a ele. Calcule e exiba o valor do desconto e o preço final.

valor_produto = float(input('Qual o valor do produto? '))
porcentagem = float(input('Porcentagem de desconto: '))

valor_desconto = valor_produto * (porcentagem / 100)
total = valor_produto - valor_desconto

print(f'O preço do produto é {valor_produto}. Desconto de {porcentagem}%')
print(f'Valor calculado de desconto: {valor_desconto}. Valor final: {total}')
