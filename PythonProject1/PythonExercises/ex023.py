# Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos dígitos separados.

# Ex: 1856
# Unidade: 6
# Dezena: 5
# Centena: 8
# Milhar: 1

# tente fazer como string e também matematicamente.

num = int(input('Digite um número entre 0 e 9.999: '))
n2 = str(num)

print(
      f'Unidade: {n2[0]}\n'
      f'Dezena:  {n2[1]}\n'
      f'Centena: {n2[2]}\n'
      f'Milhar:  {n2[3]}'
)
# Precisa de uma estrutura de repetição para funcionar direito