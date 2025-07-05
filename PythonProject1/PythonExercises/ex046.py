# Faça um programa que mostre na tela uma contagem regressiva para o estouro de fogos de artifício,
# indo de 10 até 0, com uma pausa de um segundo entre eles.

from time import sleep
for fogos in range(10, -1, -1):
    sleep(1)
    print(fogos)
print('BOOM, BLAM, POW, POW')

# Fácil