# Resolução

primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão: '))
decimo = primeiro + (10 - 1) * razao    # Fórmula para o enésimo termo de uma P.A.

for c in range(primeiro, decimo + razao, razao):
    print(c, ' → ', end='')
print('Acabou')
