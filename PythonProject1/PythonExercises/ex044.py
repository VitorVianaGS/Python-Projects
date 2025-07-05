# Elabore um programa que calcule o valor a ser pago por um produto,
# considerando seu preço normal e a condição de pagamento:

# Á vista dinheiro/cheque: 10% de desconto
# Á vista no cartão: 5% de desconto
# Em até 2x no cartão: preço normal
# 3x ou mais no cartão: 20% de juros

# print('#-' * 5,'Lojas do Seu Toba', '#-' * 5)
print(f'{' lojas do Thor ':=^40}')

valor = float(input('Valor da compra: '))
forma_pag = int(input('[1] a vista dinheiro/cheque\n'
                      '[2] a vista no cartão\n'
                      '[3] até 2x no cartão\n'
                      '[4] em 3x ou mais no cartão\n'
                      'Selecione a forma de pagamento: '))

if forma_pag == 1:
    desconto = 10 * (valor / 100)
    print(f'Sua compra de R${valor:.2f} terá 10% de desconto\n'
          f'totalizando R${valor - desconto:.2f}')

elif forma_pag == 2:
    desconto = 5 * (valor / 100)
    print(f'Sua compra de R${valor:.2f} terá 5% de desconto\n'
          f'Totalizando R${valor - desconto:.2f}')

elif forma_pag == 3:
    print(f'Sua compra de R${valor:.2f} fica em 2x de R${valor / 2:.2f} sem juros')

elif forma_pag == 4:
    parcelas = int(input('Quantas vezes quer parcelar? '))
    juros = 20 * (valor / 100)
    print(f'Sua compra de R${valor:.2f} em {parcelas}x ficará R${(valor + juros) / parcelas:.2f}\n'
          f'Totalizando R${valor + juros:.2f} com 20% de juros')
else:
    forma_pag = 0
    print('Opção inválida. Tente novamente!')