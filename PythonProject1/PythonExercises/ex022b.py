nome = str(input('Digite seu nome completo: ')).strip()

print(f'Maiusculo: {nome.upper()}\n'
      f'Minúsculo: {nome.lower()}\n'
      f'Quantidade de letras: {len(nome) - nome.count(' ')}\n')

separa = nome.split()   # .split vai separar o nome em lista

print(f'Quantidade de letras no primeiro nome: {len(separa[0])}')  # Aqui eu conto quantas letras tem na lista 0 de nome
