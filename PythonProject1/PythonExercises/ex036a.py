# Resolução

casa = float(input('Qual é o valor da casa? R$'))
salario = float(input('Qual é o valor do seu salário? R$'))
anos = int(input('Em quantos anos planeja pagar? '))

prestacao = casa / (anos * 12)
minimo = salario * 30 / 100    # Guanabara criou uma variável a mais para definir os 30% do salário

print(f'Para pagar uma casa de R${casa:.2f} em {anos} anos ',end='')
print(f'a prestação será de {prestacao:.2f}')

if prestacao <= minimo:         # se prestação < que 30% do salário...
    print('Emprestimo concedido')
else:
    print('Emprestimo negado')
