# Resolução

velocidade = float(input('Qual a velocidade atual do carro? '))
multa = (velocidade - 80) * 7

if velocidade > 80:
    print('MULTADO! Você excedeu o limite de velocidade que é de 80km/h!')
    print(f'Você passou a {velocidade:.0f}km/h, então a multa é de R${multa:.2f}!')

print('Tenha um bom dia, dirija com segurança!')