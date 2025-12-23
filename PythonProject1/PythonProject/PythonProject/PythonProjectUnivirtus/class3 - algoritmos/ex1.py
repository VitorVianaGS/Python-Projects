# Desenvolva um programa que leia dois valores numéricos inteiros e compare
# se o primeiro é maior do que o segundo, utilizando uma CONDIÇÃO SIMPLES.

# Caso seja (resultado verdadeiro), ele imprime na tela a mensagem informando
# que o primerio valor digitado é maior do que o segundo.

x = int(input('Primeiro valor: '))
y = int(input('Segundo valor: '))

if x > y:
    print(f'O valor {x} é maior do que o valor {y}!')
if x < y:
    print(f'O valor {y} é maior do que o valor {x}!')