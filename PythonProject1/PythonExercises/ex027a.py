# Resolução

n = str(input('Digite seu nome completo: ')).strip().lower()
nome = n.split()

print(f'Muito prazer em te conhecer {nome}\n'
      f'Seu primeiro nome é {nome[0]}\n'
      f'Seu ultimo nome é {nome[len(nome)-1]}!')
