# Escreva um programa que leia a velocidade de um carro.
# Se ele ultrapassa 80km/h, mostre uma mensagem dizendo que ele foi multado.
# A multa vai custar R$7,00 por cada km que ele passou acima do limite.

carro = float(input('Qual a velocidade do carro? '))

if carro <= 80:
    print('Passou dentro do limite permitido!')
else:
    print(f'Passou {carro - 80}km/h acima do limite, a multa é de R${(carro - 80) * 7:.2f}')
print('Tenha um bom dia, dirija com segurança!')