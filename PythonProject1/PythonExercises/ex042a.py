# Resolução

a = float(input('Digite o primeiro lado: '))
b = float(input('Digite o segundo lado: '))
c = float(input('Digite o terceiro lado: '))

if a + b > c and a + c > b and c + b > a:
    print(f'As retas PODEM formar um triângulo!')

    if a == b == c:
        print('Do tipo EQUILÁTERO')

    elif a != b != c != a:
        print('Do tipo ESCALÊNO')

    else:
        print('Do tipo ESÓSCELIS')

else:
    print('Não pode formar um triângulo!')