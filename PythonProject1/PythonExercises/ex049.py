# Refaça o desafio 009, mostrando a tabuada de um número que o usoário escolher,
# só que agora utilizando o laço for.

num = int(input('Digite um número: '))

for tab in range(1, 11): # Aqui vou definir o valores fixos da tabuada
    res = num * tab # Criei uma variavel para a resposta, mas não era nessesária
    print(f'{num} x {tab} = {res}')
