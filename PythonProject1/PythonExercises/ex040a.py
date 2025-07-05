# Resolução

n1 = float(input('Primeira nota: '))
n2 = float(input('Segunda nota: '))

media = (n1 + n2) / 2

print(f'tirando {n1} e {n2}, a média do aluno é {media}!')

if 7 > media >= 5: # forma matematica de escrever, mas com and tbm funciona.
    print('O aluno esta de recuperação')

elif media < 5:
    print('O aluno está reprovado')

else:
    print('O aluno está aprovado')