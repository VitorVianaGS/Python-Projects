# O somatório de 2 com 2 é menor que 4.
'''if(2 + 2 < 4):
    print('1 Verdadeiro!')'''

# O valor 7 // 3 é igual a 1 + 1.
'''if 7 // 3 == 1 + 1:
    print('2 Verdadeiro!')'''

# A soma de 3 elevado ao quadrado com 4 elevado ao quadrado é igual a 25.
'''if 3 ** 2 + 4 ** 2 == 25:
    print('3 Verdadeiro')'''

# A soma de 2, 4 e 6 é maoir que 12.
'''if 2 + 4 + 6 > 12:
    print('4 Verdadeiro!')'''

# 1387 é divisível por 19.
'''if 1387 % 19 == 0:
    print('5 Verdadeiro!')'''

# 31 é par.
'''if 31 % 2 == 0:
    print('6 Verdadeiro!)'''

# O menor valor entre: 34, 29 e 31 é menor que 30.
'''if min(34, 29, 31) < 30:
    print('7 Verdadeiro!')'''

# Se idade é maior que 60, escreva: "você tem direito aos beneficios".
'''idade = int(input('Qual a sua idade? '))
if idade > 60 :
    print('Você tem direito aos beneficios!')'''

# Se dano é igual a 10 e escudo é igual a 0, escreva você está morto!
'''dano = int(input('Qual foi o dano recebido: '))
escudo = int(input('Quanto você tem de escudo: '))
if dano > 10 and escudo == 0:
    print('Você está morto!')'''

# Se pelo menos uma das variáveis booleanas norte, sul, leste e oeste resultarem
# em True, escreva: "Você escapou".
'''norte = True
sul = False
leste = False
oeste = False
if norte == True or sul == True or leste == True or oeste == True:
    print('Você escapou!')'''

# Se o ano é divisível por 4, escreva: "Pode ser um ano bissexto". Caso contrário,
# escreva: "Definitivamente não é um ano bissexto".
'''ano = int(input('Digite um ano: '))
if ano % 4 == 0:
    print("Pode ser um ano bissexto")
else:print("Definitivamente não é um ano bissexto")'''

# Se ambas as variáveis cima e baixo forem True, escreva: "Decida- se!", caso contrário
# escreva: "você escolheu um caminho!"
'''cima = False
baixo = True
if cima and baixo == True:
    print('Decida-se')
else:
    print('Você escolheu um caminho!')'''

# Faça um algoritmo que receba três valores, representando os lados de um
# triângulo fornecidos pelo usoário. Verifique se os valores formam um triâmgulo
# e classifique como:
# Equilátero (três lados iguais)
# Isósceles (dois lados iguais)
# Escaleno (três lados diferentes)
'''a = int(input('Tamanho do lado A: '))
b = int(input('Tamanho do lado B: '))
c = int(input('Tamanho do lado C: '))
if (a > b + c or b > a + c or c > b + a) and (a > 0 and b > 0 and c > 0):
    if a == b and b == c:
        print('Você tem um triângulo Equilátero!')
    else:
        if a == b or a == c or b == c:
            print('Você tem um triângulo Isósceles!')
        else:
            print('Você tem um triângulo Escaleno!')
else:
    print('Não forma um triângulo!')'''

# Escreva um algoritmo que leia dois valores numéricos e que pergunte ao usoário
# qual operação ele deseja realizar: adição(+), subtração(-), multiplicação(*)
# ou divisão(/). Exiba na tela o resultado da operação desejada.
'''print('Calculadora\n'
      '+ adição\n'
      '- subtração\n'
      '* multiplicação\n'
      '/ divisão\n')
operador = input('Qual operação deseja realizar: ')
n1 = int(input('Digite o 1º número: '))
n2 = int(input('Digite o 2º número: '))

if operador == '+':
    print(f'{n1} + {n2} = {n1 + n2}')
elif operador =='-':
    print(f'{n1} - {n2} = {n1 - n2}')
elif operador == '*':
    print(f'{n1} * {n2} = {n1 * n2}')
elif operador == '/':
    print(f'{n1} / {n2} = {n1 / n2}')
else:
    print('Escolha um operador válido!')'''

# Escreva um programa que calcule o preço a pagar pelo fornecimento de energia
# elétrica. Pergunte a quantidade de kwh consumida e o tipo de intalação: R
# para residências, I para industrias e C para comércios.

# Residencial
# Até  500 kwh - R$0.40
# Acima de 500 kwh - R$0.65

# Comercial
# Até  1000 kwh - R$0.55
# Acima de 1000 kwh - R$0.60

# Industrial
# Até  5000 kwh - R$0.55
# Acima de 5000 kwh - R$0.60

qtd_kwh = int(input('Quantidade de kwh consumida: '))
print('Tipo de Instalação\n'
      '[R] Residêncial\n'
      '[I] Industrial\n'
      '[C] Comercial')
tipo_inta = input('Tipo de instalação: ')

if tipo_inta == 'r':
    if qtd_kwh >= 500:
        preco = 0.65
    else:
        preco = 0.40
    print(f'O total a pagar é: {preco * qtd_kwh}')

elif tipo_inta == 'c':
    if qtd_kwh >= 1000:
        preco = 0.60
    else:
        preco = 0.55
    print(f'O total a pagar é: {preco * qtd_kwh}')

elif tipo_inta == 'i':
    if qtd_kwh >= 5000:
        preco = 0.60
    else:
        preco = 0.55
    print(f'O total a pagar é: {preco * qtd_kwh}')
else:
    print('Instalação inválida! Encerrando...')