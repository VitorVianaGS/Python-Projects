# Resolução

salario = int(input('Qual é o seu salário? R$'))

if salario > 1250:
    aumento = salario + (salario * 10 / 100)
else:
    aumento = salario + (salario * 15 / 100)
print(f'Seu salário atual é de {aumento}')
