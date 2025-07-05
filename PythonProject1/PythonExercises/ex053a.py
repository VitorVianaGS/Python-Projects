# Resolução

frase = str(input('Digite uma frase: ')).strip().upper() # tira os espaços das estremidades e coloca tudo em maiusculas
palavra = frase.split() # Divide a frase em palavras
junto = ''.join(palavra) # tira os espaços vazios da frase, transformando em uma palavra unica
inverso = '' # Vai guardar os caracteres de 'junto' invertido

for letra in range(len(junto) - 1, - 1, - 1): # A primira letra de trás p frente letra é -1, a última de trás pra frente é -1 e ler de trás para frente é -1 ☻
    inverso += junto[letra] # inverso é a soma de inverso + cada letra de junto, lido de trás para frente
print(f'A frase {junto} fica {inverso}')

if inverso == junto:
    print('Temos um palíndromo')
else:
    print('Não é um palíndromo')
