n = input('Digite quelquer coisa: ')
print(f'só tem numeros? {n.isnumeric()}')
print(f'só tem letras? {n.isalpha()}')
print(f'tem letras ou numeros? {n.isalnum()}')
print(f'só tem letras maiusculas? {n.isupper()}')
print(f'só tem letras minusculas? {n.islower()}')
print(f'só tem espaços? {n.isspace()}')
print(f'esta capitalizada? {n.istitle()}')
print(f'o tipo primitivo desse valor é: {type(n)}')

'''
Outro metodo

n = input('digite algo: ')
print('só tem numeros?',n.isnumeric())
'''