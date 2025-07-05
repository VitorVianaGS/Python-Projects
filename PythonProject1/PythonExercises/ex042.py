# Refaça o desafio 35 dos triângulos,
# acrescentando o recurso de mostrar que tipo de triângulo será formado:

# Equilátero: Todos os lados são iguais.
# Isóscelis: Dois lados são iguais.
# Escaleno: Todos os lados diferentes

a = float(input('Digite o primeiro lado: '))
b = float(input('Digite o segundo lado: '))
c = float(input('Digite o terceiro lado: '))

if a + b > c and a + c > b and c + b > a:
    print(f'As retas PODEM formar um triângulo!')

    if a == b == c:
        print('Do tipo EQUILÁTERO')

    elif a == b or a == c or b == c:
        print('Do tipo ISÓSCELIS')

    elif a != b and a != c and c != b:
        print('Do tipo ESCALÊNO')

else:
    print('Não pode formar um triângulo!')
