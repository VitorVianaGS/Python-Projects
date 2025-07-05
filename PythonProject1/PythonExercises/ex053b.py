frase = str(input('Digite uma frase: ')).strip().upper()
palavra = frase.split()
junto = ''.join(palavra)
inverso = ''

for letra in range(len(junto) -1, -1, -1):
    inverso += junto[letra]
if junto == inverso:
    print('Temos um palindromo')
else:
    print('Não é um palindromo')
print(f'A frase {junto} fica {inverso}')
