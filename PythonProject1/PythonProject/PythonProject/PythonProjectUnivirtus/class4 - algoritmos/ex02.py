# Escreva um algoritmo que mostra na tela, quetro produtos
# a serem comprados em uma lanchonete:

# Coxinha - R$ 5,00
# Pastel - R$ 7,00
# Café - R$ 4,00
# Suco - R$ 6,00

print('Bem vindo a Lanchonete!\n'
      '[1]Coxinha - R$ 5,00\n'
      '[2]Pastel - R$ 7,00\n'
      '[3]Café - R$ 4,00\n'
      '[4]Suco - R$ 6,00\n'
      '[5]SAIR')

# Faça um algoritmo em que você seleciona o produto que quer comprar e a quantidade.
# Faça isso até que decida encerrar o programa.
# Ao final, mostre o valor final do produto a ser pago.

total = 0
while True:
    op = int(input('Escolha seu pedido: '))

    if op == 1:
        qtd = int(input('Quantidade: '))
        total = total + qtd * 5
    elif op == 2:
        qtd = int(input('Quantidade: '))
        total = total + qtd * 7
    elif op == 3:
        qtd = int(input('Quantidade: '))
        total = total + qtd * 4
    elif op == 4:
        qtd = int(input('Quantidade: '))
        total = total + qtd * 6
    elif op == 5:
        break
    else:
        print('Opção inválida! Escolha outra opção!')
print(f'Total: R${total}')