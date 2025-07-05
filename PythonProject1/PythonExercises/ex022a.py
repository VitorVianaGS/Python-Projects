# Resolução

nome = str(input('Digite seu nome completo: ')).strip()

print(f'Seu nome em maiusculo é: {nome.upper()}\n'
      f'Seu nome em minusculo é: {nome.lower()}\n'
      f'Seu nome tem {len(nome) - nome.count(' ')} letras (sem espaços)\n'   # Contou quantas letras tem no nome e subtraiu a quantidade de espaços do nome
      f'Seu primeiro nome tem {nome.find(' ')} letras?')                     # .find(' ') mostra onde começou o primeiro espaço
