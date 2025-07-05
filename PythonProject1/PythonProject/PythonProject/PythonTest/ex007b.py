n1 = int(input('digite um valor: '))
n2 = int(input('digite outro: '))
s = n1 + n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2

print('A soma vale {},\n o produto vale {} \n e a divisão é {:.3f}!'.format(s, m, d), end=' ')
print('\n A divisão inteira é {} \n e a potência é {}'.format(di, e))

# end='' serve para continuar a linha, caso seja 2 se tornará 1
# \n serve para quebrar a linha (o oposto de end='')
# {:.3f} serve para formatar numeros reais e limitar a quantidade de numeros que quer depois do ponto
