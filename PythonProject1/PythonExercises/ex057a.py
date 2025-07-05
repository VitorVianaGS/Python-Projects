# Minha tentativa

sexo = str(input('Informe seu sexo [M/F]: ')).strip().upper() # funciona sem selecionar a primeira letra

while sexo not in 'MF':
    sexo = str(input('Dados inválidos. Informe seu sexo [M/F]: ')).strip().upper()
else:
    print(f'Sexo {sexo} registrado com sucesso!')

# Não precisava do else mas entendi a lógica
