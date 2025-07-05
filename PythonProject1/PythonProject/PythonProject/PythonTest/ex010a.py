n1 = float(input('Digite sua nota: '))
n2 = float(input('Digite outra nota: '))
m = (n1 + n2) / 2

print(f'Sua media é {m:.1f}')

if m >= 6:
    print('Parabéns, sua média é boa!')
else:
    print('Sua média esta ruim, estude mais!')
