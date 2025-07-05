# Resolucão

print(f'{' lojas Guanabara ':=^40}')

preco = float(input('Preço das compras: R$'))
print('''Formas de Pagamento
[ 1 ] À vista dinheiro/cheque 
[ 2 ] À vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão''')
opcao = int(input('Qual é a opção? '))

if opcao == 1:
    total = preco - (preco * 10 / 100)
elif opcao == 2:
    total = preco - (preco * 5 / 100)
elif opcao == 3:
    total = preco
    parcelas = total / 2
    print(f'Sua compra será parcelada em 2x de R${parcelas:.2f} SEM JUROS')
elif opcao == 4:
    total = preco + (preco * 20 / 100)
    totalparc = int(input('Quantas parcelas? '))
    parcelas = total / totalparc
    print(f'Sua compra será parcelada em {totalparc}x de R${parcelas:.2f} COM JUROS')
else:
    total = preco
    print(f'Opção inválida de pagamento. Tente novamente')

print(f'Sua compra de R${preco:.2f} vai custar R${total:.2f} no final!')
