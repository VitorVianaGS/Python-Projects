# Mesmo exercício anterior, porém utilizando elif.

print(10 * '|*')
print('Bem vindo a Quitanda!')
print(10 * '|*')
print('[1] Maçã.......R$2.30\n'
      '[2] Laranja....R$3.60\n'
      '[3] Banana.....R$1.85')
print(10 * '|*')

fruta = int(input('Digite o número da fruta desejada: '))
qtd = int(input('Informe quantas vai querer: '))

if fruta == 1:
    pagar = qtd * 2.30
    print(f'Você comprou {qtd} maçãs. O total a pagar é {pagar}')
elif fruta == 2:
    pagar = qtd * 3.60
    print(f'Você comprou {qtd} laranjas. O total a pagar é {pagar}')
elif fruta == 3:
    pagar = qtd * 1.85
    print(f'Você comprou {qtd} bananas. O total a pagar é {pagar}')
else:
    print('Profuto inexistente!')