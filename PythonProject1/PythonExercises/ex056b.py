# Meu código comentado:

# Variáveis para armazenar a soma das idades e o resultado da média
idademedia = 0
idaderesult = 0

# Variáveis para armazenar o nome e a idade do homem mais velho
homvelid = 0
homvelnom = ''

# Variável para contar quantas mulheres têm menos de 20 anos
mulherjov = 0

# Loop para coletar dados de 4 pessoas
for dados in range(1, 5):
    # Solicita o nome da pessoa
    nome = str(input(f'Nome da {dados}ª pessoa: '))

    # Solicita a idade da pessoa
    idade = int(input(f'Idade da {dados}ª pessoa: '))

    # Solicita o sexo da pessoa ('m' para masculino, 'f' para feminino)
    sexo = input(f'Qual o sexo da {dados}ª pessoa (m/f): ')

    # Soma das idades para cálculo da média
    if dados == 1:
        idademedia = idade  # Se for a primeira pessoa, inicializa a soma
    else:
        idademedia += idade  # Para as demais, soma a idade

        # Calcula a média dividindo pela quantidade total de pessoas (4)
        idaderesult = idademedia / 4

        # Verifica se a pessoa é um homem e se é o mais velho até o momento
    if sexo == 'm' and idade > homvelid:
        homvelnom = nome  # Atualiza o nome do homem mais velho
        homvelid = idade  # Atualiza a idade do homem mais velho

    # Verifica se a pessoa é uma mulher com menos de 20 anos
    if sexo == 'f' and idade < 20:
        mulherjov += 1  # Incrementa o contador de mulheres jovens

# Exibe os resultados finais
print(f'A média de idade do grupo é de {idaderesult:.2f} anos.')
print(f'O homem mais velho se chama {homvelnom} e tem {homvelid} anos')
print(f'E {mulherjov} mulheres têm menos de 20 anos')
