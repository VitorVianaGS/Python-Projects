# Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.
# Para salários acima de R$1,250.00, calcule um aumento de 10%.
# Para os inferiores ou iguais o aumento é de 15%.

salario = int(input('Qual o seu salário? R$'))

if salario > 1250:
    aumento = 10 * (salario / 100)
    print(f'Seu salário de {salario} com 10% de aumento será {salario + aumento}!')

if salario <= 1250:
    aumento = 15 * (salario / 100)
    print(f'Seu salário de {salario} com 15% de aumento fica {salario + aumento}!')

# Funciona