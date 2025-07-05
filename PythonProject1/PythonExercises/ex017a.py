# resolução (matematica)

co = float(input('Digito o cateto oposto: '))
ca = float(input('Digite o cateto adjacente: '))
hi = (co ** 2 + ca ** 2) ** (1/2) # ** (1/2) significa raiz quadrada

print(f'A hipotenusa vai medir {hi:.2f}')
