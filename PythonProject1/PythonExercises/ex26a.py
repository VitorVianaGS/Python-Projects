# Resolução

frase = str(input('Escreva uma frase: ')).strip().lower()

print(f'A letra "A" aparece {frase.count('a')} vezes na frase\n'
      f'A primeira letra "A" foi encontrada na posição {frase.find('a') + 1}\n' # + 1 é só para começar a contar do 1 e não do 0.
      f'A ultima letra "A" foi encontrada na posição {frase.rfind('a') + 1}')
