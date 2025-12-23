# Supanha que você é um colecionador de jogos de videogame. Escreva um algoritmo que permita cadastrar esses jogos
# informando o nome e a qual videogame ele pertence.

# Para isso, crie um menu de opções contendo: cadastrar novo item, listar tudo que foi cadastrado e sair.

# Para resolver esse exercício, crie pelo menos uma função para cada item do menu.

# Além disso, armazene todos os dados em arquivo de texto que deve ser salvo em disco e manter os dados cadastrados.

def validador(pergunta, min, max):
    '''
        Verifica se a escolha do usoário este entre as disponíveis na lista

        :param pergunta: Direciona o usoário ao que fazer.
        :param min: Primeiro valor da lista de escolha.
        :param max: Ùltimo valor da lista de escolha.
        :return: A resposta ao que o usoário digitou
    '''
    x = int(input(pergunta))
    while x < min or x > max:
        x = int(input(pergunta))
    return x

def arquivoExiste(nomeArquivo):
    '''
        Verifica se o arquivo existe tentando abrir o arquivo e fechando logo em seguida.
        Ele faz isso tentando abrir a função nomeArquivo.

        :param nomeArquivo: Onde verifica se está localizado.
        :return: Retorna a resposta para o if.
    '''
    try:
        a = open(nomeArquivo, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criarArquivo(nomeArquivo):
    '''
        Verifica se o arquivo existe tentando abrir o arquivo e fechando logo em seguida.
        Ele faz isso tentando abrir a função nomeArquivo.

        :param nomeArquivo: Onde verifica se está localizado.
        :return: Retorna a resposta para o if.
    '''
    try:
        a = open(nomeArquivo, 'at+')
        a.close()
    except:
        print('Erro ao criar arquivo...')
    else:
        print(f'Arquivo {nomeArquivo} foi criado com sucesso!')

def cadastrarJogo(nomeArquivo, nomeJogo, nomeVideogame):
    '''
        Adiciona um novo jogo no arquivo de texto.

        :param nomeArquivo: Nome do arquivo onde será salvo o jogo.
        :param nomeJogo: Nome do jogo a ser cadastrado.
        :param nomeVideogame: Console ao qual o jogo pertence.
        :return: Não retorna nada, apenas grava os dados no arquivo.
        '''
    try:
        a = open(nomeArquivo, 'at')
    except:
        print('Erro ao abrir o arquivo...')
    else:
        a.write(f'{nomeJogo};{nomeVideogame}\n')
    finally:
        a.close()

def listarArquivo(nomeArquivo):
    '''
        Lê o conteúdo do arquivo de texto e exibe todos os jogos cadastrados.

        :param nomeArquivo: Nome do arquivo que será lido.
        :return: Não retorna nada, apenas imprime na tela os dados encontrados.
        '''
    try:
        a = open(nomeArquivo, 'rt')
    except:
        print('Erro ao ler o arquivo...')
    else:
        print(a.read())
    finally:
        a.close()


# Programa principal

arquivo = 'games.txt'
if arquivoExiste(arquivo):
    print('Arquivo existe no computador!')
else:
    print('Arquivo inexistente!')
    criarArquivo(arquivo)
while True:
    print('MENU\n'
          '[1] Adicionar jogo\n'
          '[2] Mostrar lista de jogos\n'
          '[3] Sair')

    op = (validador('Escolha uma opção: ', 1, 3))
    if op == 1:
        print('Adicionar novo jogo...')
        nomeJogo = input('Nome do jogo: ')
        nomeVideogame = input('Nome do videogame: ')
        cadastrarJogo(arquivo, nomeJogo, nomeVideogame)
    elif op == 2:
        print('Mostrar lista de jogos...')
        listarArquivo(arquivo)
    elif op == 3:
        print('Encerrando...')
        break

# primeiro verificar se o arquivo existe, se não existir tenho que criar.
