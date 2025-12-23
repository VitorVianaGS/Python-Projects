
print('*-' * 20)
print('Bem vindo a loja do Vitor Viana!')
print('*-' * 20)

valor_pedido = int(input('Qual o valor do pedido: '))
qtd_parcelas = int(input('Quantidade de parcelas: '))

if qtd_parcelas < 4: # Até 3 parcelas não é cobrado juros.
    valor_parcela = (valor_pedido * (1 + 0)) / qtd_parcelas
    valor_total_parcelado = valor_parcela * qtd_parcelas

elif qtd_parcelas >= 4 and qtd_parcelas < 6:
    # Acrescenta juros ao valor inicial e divide
    # pela quantidade de parcelas escolhida.
    valor_parcela = (valor_pedido * (1 + 4 / 100)) / qtd_parcelas
    valor_total_parcelado = valor_parcela * qtd_parcelas

elif qtd_parcelas >= 6 and qtd_parcelas < 9:
    valor_parcela = (valor_pedido * (1 + 8 / 100)) / qtd_parcelas
    # Soma o valor da parcela com juros + quantidade de
    # parcelas para mostrar o valor total a ser pago.
    valor_total_parcelado = valor_parcela * qtd_parcelas

elif qtd_parcelas >= 9 and qtd_parcelas < 13:
    valor_parcela = (valor_pedido * (1 + 16 / 100)) / qtd_parcelas
    valor_total_parcelado = valor_parcela * qtd_parcelas

else:
    valor_parcela = (valor_pedido * (1 + 32 / 100)) / qtd_parcelas
    valor_total_parcelado = valor_parcela * qtd_parcelas

print(f'O valor das parcelas é de: R${valor_parcela:.2f}')
# :.2f deixa apenas duas casas após a virgula.
print(f'O valor total parcelado é de: R${valor_total_parcelado:.2f}')