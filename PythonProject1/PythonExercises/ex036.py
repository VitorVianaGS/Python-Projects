# Escreva um programa para aprovar o emprestimo bancario para a compra de uma casa.
# O programa vai perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
# Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o empréstimo será negado.

casa = float(input('Qual é o valor da casa? R$'))
salario = float(input('Qual é o valor do seu salário? R$'))
anos = int(input('Em quantos anos planeja pagar? '))

# valor da prestação mensal
pm = casa / (anos * 12)

# prestação mensal menor que 30% do salario
if pm < (salario * 30) / 100:
    print(f'Para pagar uma casa de R${casa:.2f} em {anos:.0f} anos a prestação será de \033[1;33mR${pm:.2f}\033[m\n'
          f'\033[1;32mEmpréstimo APROVADO!\033[m ')
else:
    print(f'Para pagar uma casa de R${casa:.2f} em {anos:.0f} anos a prestação será de \033[1;33mR${pm:.2f}\033[m\n'
          f'\033[1;31mEmprestimo NEGADO\033[m ')

# Finalizado com maestria, só precisei do gpt para lembrar a formula de porcentagem.
# Consegui acrescentar cores e quebra de linha.