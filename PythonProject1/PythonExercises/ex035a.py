# Resolução

a = float(input('Digite o primeiro lado: '))
b = float(input('Digite o segundo lado: '))
c = float(input('Digite o terceiro lado: '))

if a < b + c and b < a + c and c < b + a:
    print(f'As retas PODEM formar um triângulo!')
else:
    print('As retas NÃO podem formar um triângulo!')
