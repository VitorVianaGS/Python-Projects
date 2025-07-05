# isso se refere a base numerica posso estudar sobre a parte ou pular para o resultado.

# Escreva um programa que leia um número inteiro qualquer e peça para o usoário escolher qual será a base de conversão
# 1 para binário
# 2 para octal
# 3 para hexadecimal

numero = int(input(f'\033[1;34m' + '#-' * 20 + '\033[m\n'
                       f'\033[1mDigite um número inteiro: \033[m'))

base = int(input(f'Digite \033[1;32m1\033[m para binário\n'
                 f'Digite \033[1;33m2\033[m para octal\n'
                 f'Digite \033[1;31m3\033[m para hexadecimal\n'
                 f'Digito: '))

if base == 1:
    print(f'O número {numero} em binário é {bin(numero)[2:]}')
elif base == 2:
    print(f'O número {numero} em octal é {oct(numero)[2:]}')
elif base == 3:
    print(f'O número {numero} em hexadecimal é {hex(numero)[2:]}')
else:
    print('Opção inválida!')
