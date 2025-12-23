# Um cinema cobra preços diferentes para os ingressos, de acordo com a idade da pessoa.
# Se a pessoa tiver menos de 3 anos de idade, o ingresso será gratuito; se tiver entre 3 e 12
# o ingresso custará R$15; se tiver mais de 12 anos, custará 30.

# Escreva um laço em que você pergunte a idade dos usoários, então, informe-lhes o preço do ingresso do cinema.

# Encerre o laço, usando um break quando o usoário digitar zero.

# Após encerrar o laço, apresente na tela o total de pessoas que compraram ingressos, o total de dinheiro arrecadado
# e a média de idade das pessoas.

total = 0
lucro = 0
ac_idade = 0

while True:
    idade = int(input('Informe a sua idade ou zero para sair: '))

    if idade == 0:
        print('Encerrando...')
        break

    elif idade <= 2:
        print('Este ingresso é gratuito!')
        total += 1
        ac_idade += idade

    elif idade <= 12:
        print('Este ingresso custa: R$15')
        total += 1
        lucro += 15
        ac_idade += idade

    elif idade > 12:
        print('Este ingresso custa: R$30')
        total += 1
        lucro += 30
        ac_idade += idade

    elif idade == 0:
        print('Encerrando...')
        break

media = ac_idade / total
print(f'Ingressos comprados: {total}\n'
      f'Lucro arrecadado: {lucro}\n'
      f'Média de idade: {media}')