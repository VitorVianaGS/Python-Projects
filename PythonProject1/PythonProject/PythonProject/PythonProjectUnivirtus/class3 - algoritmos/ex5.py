# Escreva um algoritmo em Python em que o usoário escolhe se quer comprar
# maçãs, laranjas ou bananas. Deverá ser apresentado na tela um menu com
# as opções: 1 para maçã, 2 para laranja, e 3 para banana.

# Após escolhida a fruta, deve-se digitar quantas unidades se quer comprar.
# O algoritmo deve calcular o preço total a pagar do produto escolhido e
# mostra-lo na tela.

# Considere que uma maçã custa R$ 2.30, uma laranja R$ 3.60, e uma banana R$ 1.85.
print(10 * '|*')
print('Bem vindo a Quitanda!')
print(10 * '|*')
print('[1] Maçã.......R$2.30\n'
      '[2] Laranja....R$3.60\n'
      '[3] Banana.....R$1.85')
print(10 * '|*')

fruta = int(input('Digite o número da fruta desejada: '))
qtd = int(input('Informe quantas vai querer: '))

if fruta ==1:
    pagar = qtd * 2.3
    print(f'Você comprou {qtd} maças. O total a pagar é {pagar}')
else:
    if fruta == 2:
        pagar = qtd * 3.6
        print(f'Você comprou {qtd} laranjas. O total a pagar é {pagar}')
    else:
        if fruta == 3:
            pagar = qtd * 1.85
            print(f'Você comprou {qtd} bananas. O total a pagar é {pagar}')
        else:
            print('Produto inexistente!!!')
