# Resolução

distancia = float(input('Digite a distância da sua viagem: '))
print(f'Você está prestes a começar uma viagem de {distancia} kilometros!')

preco = distancia * 0.50 if distancia <= 200 else distancia * 0.45    # isso pode ser chamado de:
                                                                      # if in line, operador ternario ou
print(f'O preço da sua viagem será de R${preco:.2f}')                 # if simplificado.
