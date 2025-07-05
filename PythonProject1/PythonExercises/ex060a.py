# Tentativa com laço for

n = int(input('Digite um número para saber seu Fatorial: '))
f = 1

for c in range(n, 1, -1):
    f *= c
    c -= 1
print(f)

# Concluído com sucesso!