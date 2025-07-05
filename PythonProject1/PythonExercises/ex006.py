# Crie um algoritmo que leia um número e mostre seu dobro,
# seu triplo e a sua raiz quadrada

a = int(input('Digite um numero inteiro: '))

#print('O dobro de {} é {} \no triplo de {} é {} \na raiz quadrada de {} é {:.2f}'.format(a, (a*2), a, (a*3), a, a**(1/2)))

#print('O dobro de {} é {} \no triplo de {} é {} \na raiz quadrada de {} é {:.2f}'.format(a, (a*2), a, (a*3), a, pow(a, (1/2))))
# a função pow(n, (1/2)) tambem calcula a raiz

print(f'O dobro de {a} é {a*2} \n o triplo de {a} é {a*3} \n a raiz quadrada de {a} é {a ** (1/2):.2f}')
