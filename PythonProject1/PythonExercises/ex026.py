# Faça uma programa que leia uma frase pelo teclado e mostre:
# Quantas vezes aparece a letra 'a'.
# Em que posição aparece a primeira letra 'a'.
# Em que posição aparece a última letra 'a'.

frase = str(input('Escreva uma frase: ')).strip().lower()
letra = 'a'

print(f'A frase tem {frase.count(letra)} "A"\n'
      f'A primeira esta na posição {frase.find(letra)}\n'
      f'E a última esta na posição {frase.rfind(letra)}.')
