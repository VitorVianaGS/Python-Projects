nome = str(input('Qual é o seu nome? ')).title()

if nome == 'Vitor':
    print('Que nome bonito!!!')
elif nome == 'Maria' or nome == 'José' or nome == 'João':
    print('Seu nome é bem popular no Brasil!')
elif nome in 'Ana Juliana Creusa Talita':
    print('Que belo nome feminino!')
else:
    print('Seu nome é bem normal.')
print(f'Tenha um ótimo dia, {nome}!')