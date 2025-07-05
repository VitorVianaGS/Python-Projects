# resolução (importação)
import math

co = float(input('Digite o cateto oposto: '))
ca = float(input('Digite o cateto adjacente: '))
hi = math.hypot(co, ca)
# Também poderia escrever 'from math import hypot' mas na variavel 'hi' teria que apagar a referencia 'math.'

print(f'A hipotenusa vai medir {hi:.2f}')
