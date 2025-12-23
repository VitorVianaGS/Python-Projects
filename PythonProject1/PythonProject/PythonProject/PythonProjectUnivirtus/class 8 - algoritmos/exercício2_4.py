# Apresentação do menú.
print('*-' * 30)
print('Bem vindo ao restaurante do Vitor Gabriel de Souza Viana!')
print('*-' * 30)
print('--' * 14,'Menú','--' * 14)
print('--| Tamanho | Bife Acebolado(BA) | Filé de Frango(FF) |--\n'
      '--|    P    |        R$ 16,00    |        R$ 15,00    |--\n'
      '--|    M    |        R$ 18,00    |        R$ 17,00    |--\n'
      '--|    G    |        R$ 22,00    |        R$ 21,00    |--')
print('*-' * 30)

# Esse é o acumulador dos valores dos pedidos
total = 0

while True:
    sabor = input('Selecione um sabor(BA/FF): ').upper()

    # Verifica se o sabor é valido.
    if sabor in ('BA', 'FF'):
        tamanho = input('Selecione um tamanho (P/M/G): ').upper()
        # Verifica se o tamanho é valido.
        if tamanho not in ('P', 'M', 'G'):
            print('Tamanho inválido! Tente novamente...\n')
            continue

        # Define os preços e tamanhos de BA.
        if sabor in 'BA':
            if tamanho == 'P':
                total += 16
                print('Você pediu Bife Acebolado no tamanho P: R$ 16,00\n')
            elif tamanho == 'M':
                total += 18
                print('Você pediu Bife Acebolado no tamanho M: R$ 18,00\n')
            elif tamanho == 'G':
                total += 22
                print('Você pediu Bife Acebolado no tamanho G: R$ 22,00\n')

        # Define os preços e tamanhos de FF.
        elif sabor in 'FF':
            if tamanho == 'P':
                total += 15
                print('Você pediu Filé de Frango no tamanho P: R$ 15,00\n')
            elif tamanho == 'M':
                total += 17
                print('Você pediu Filé de Frango no tamanho M: R$ 17,00\n')
            elif tamanho == 'G':
                total += 21
                print('Você pediu Filé de Frango no tamanho G: R$ 21,00\n')

        # Define se o usoário acrescenta algo ou encerra o programa.
        final = input('Deseja pedir mais alguma coisa? (S/N): ').upper()
        if final == 'S':
            continue
        elif final == 'N':
            print(f'O valor total a ser pago: R$ {total}')
            break
    else:
        print('Sabor inválido! Tente novamente...\n')
