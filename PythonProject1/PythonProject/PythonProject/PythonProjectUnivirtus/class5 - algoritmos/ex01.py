# Escreva uma função que calcule o fatorial de um número recebido como parâmetro e retorne o seu resultado.
# Faça uma validação dos dados por meio de uma outra função, permitindo que somente valores positivos sejam aceitos.
# Crie o help da sua função.

def validador(pergunta, min, max):
    x = int(input(pergunta))
    while((x < min) or (x > max)):
        x = int(input(pergunta))
    return x

def fatorial(num):

    """
    Calcular o fatorial de um número inteiro.

    :param num: O valor a ser calculado o fatorial.
    :return: Mostra o resultado de num.
    """

    fat = 1
    if num == 0:
        return fat
    for i in range(1, num + 1, 1):
        fat *= i
    return fat

x = validador('Digite o valor para saber o fatorial: ', 0, 999)
print(f'{x}! = {fatorial(x)}')
