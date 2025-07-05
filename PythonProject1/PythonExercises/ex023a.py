n2 = int(input('Digite um numero entre 0 e 9.999: '))

print(
      f'Unidade: {(n2 // 1) % 10}\n'
      f'Dezena:  {(n2 // 10) % 10}\n'
      f'Centena: {(n2 // 100) % 10}\n'
      f'Milhar:  {(n2 // 1000) % 10}'
)
