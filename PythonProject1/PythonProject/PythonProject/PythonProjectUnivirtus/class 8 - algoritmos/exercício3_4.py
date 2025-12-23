# Apresentação da loja e do menu
print('*-' * 20)
print('Bem vindo a loja do Vitor Viana!')
print('*-' * 20)
print('[MCS] Manga Curta Simples\n'
      '[MLS] Manga Longa Simples\n'
      '[MCE] Manga Curta Estampada\n'
      '[MLE] Manga Longa Estampada')

# Irá retornar o valor sobre o modelo escolhido e o preço unitário
def escolha_modelo():
    while True:
        modelo = input('\nEntre com o modelo desejado: ').upper()
        if modelo == 'MCS':
            return modelo, 1.80
        elif modelo == 'MLS':
            return modelo, 2.10
        elif modelo == 'MCE':
            return modelo, 2.90
        elif modelo == 'MLE':
            return modelo, 3.20
        else:
            print('Escolha inválida! Entre com o modelo novamente...\n')

# Calcula o desconto sobre a quantidade de camisetas
def num_camisetas(preco_unitario):
    while True:
        try:
            qtd = int(input('\nEntre com o número de camisetas: '))
            # Define a quantidade de desconto
            if qtd < 20:
                desconto = 0
            elif qtd >= 20 and qtd < 200:
                desconto = 5
            elif qtd >= 200 and qtd < 2000:
                desconto = 7
            elif qtd >= 2000 and qtd <= 20000:
                desconto = 12
            else:
                print('Não aceitamos tantas camisetas de uma vez')
                continue
            # Calcula o total sem desconto
            total_sem_desconto = qtd * preco_unitario

            # Calcula o total com desconto
            total_com_desconto = total_sem_desconto * (1 - desconto / 100)
            return qtd, desconto, total_sem_desconto, total_com_desconto

        except ValueError:
            print('Por favor, entre com número de camisetas novamente.\n')

# Define o valor do frete
def frete():
    while True:
        try:
            opcao = int(input('\n[1] Frete por transportadora - R$ 100,00\n'
                              '[2] Frete por Sedex - R$ 200,00\n'
                              '[0] Retirar pedido na fábrica - R$ 0,00\n'
                              'Escolha o tipo de frete: '))
            if opcao == 1:
                return 100
            elif opcao == 2:
                return 200
            elif opcao == 0:
                return 0
            else:
                print('Opção inválida!\n')
        except ValueError:
            print('Opção inválida! Tente novamente...')

# Programa principal

# Pega as variaveis de dentro das funções e armazena
# os valores retornados em variáveis
modelo, preco_unitario = escolha_modelo()
qtd, desconto, total_sem_desconto, total_com_desconto = num_camisetas(preco_unitario)
valor_frete = frete()

total_final = total_com_desconto + valor_frete

print(f'\nModelo escolhido: {modelo}\n'
      f'Preço unitário: R$ {preco_unitario}\n'
      f'Desconto de {desconto}% \n'
      f'Total sem desconto: R$ {total_sem_desconto}\n'
      f'Total com desconto: R$ {total_com_desconto}\n'
      f'Frete: R$ {valor_frete}\n'
      f'{"*-"*20}\n'
      f'Total a pagar: R$ {total_final}')
