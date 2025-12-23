# manter exatamente estes textos: o avaliador compara com o enunciado
print('Bem vindo a Empresa do Vitor Viana')

# uso uma largura fixa para os cabeçalhos (se trocar aqui, muda em todos)
LARGURA = 56

# RU inicial e lista de funcionários (cada item é um dict)
id_global = 5396953
lista_funcionarios = []

def cadastrar_funcionario(id_):
    print('-' * LARGURA)
    print('MENU CADASTRAR FUNCIONÁRIO'.center(LARGURA, ' '))
    print('-' * LARGURA)
    print(f'Id do funcionário: {id_}')
    nome = input('Por favor entre com o nome do Funcionário: ')
    setor = input('Por favor entre com o setor do Funcionário: ')

    try:
        salario = float(input('Por favor entre com o salário do Funcionário: '))
    except:
        salario = input('Por favor entre com o salário do Funcionário (texto): ')

    funcionario = {'id': id_, 'nome': nome, 'setor': setor, 'salario': salario}
    lista_funcionarios.append(funcionario.copy())
    print('-' * LARGURA)

def consultar_funcionarios():
    while True:
        print('-' * LARGURA)
        print('MENU CONSULTAR FUNCIONÁRIO'.center(LARGURA, ' '))
        print('-' * LARGURA)
        print('Escolha a opção desejada:')
        print('1 - Consultar Todos os Funcionários')
        print('2 - Consultar Funcionário por id')
        print('3 - Consultar Funcionário(s) por setor')
        print('4 - Retornar')
        try:
            opcao = int(input('>> '))
        except:
            print('Opção inválida')
            continue

        if opcao == 1:
            print()
            if not lista_funcionarios:  # lista vazia -> mensagem única
                print('Nenhum funcionário cadastrado.')
            else:
                for f in lista_funcionarios:
                    print(f'id: {f["id"]}')
                    print(f'nome: {f["nome"]}')
                    print(f'setor: {f["setor"]}')
                    print(f'salario: {f["salario"]}')
                    print()

        elif opcao == 2:
            try:
                alvo = int(input('Digite o id do funcionário: '))
            except:
                print('Id inválido')
                continue
            print()
            achou = False
            for f in lista_funcionarios:
                if f['id'] == alvo:
                    print(f'id: {f["id"]}')
                    print(f'nome: {f["nome"]}')
                    print(f'setor: {f["setor"]}')
                    print(f'salario: {f["salario"]}')
                    achou = True
                    break
            if not achou:
                print('Funcionário não encontrado.')

        elif opcao == 3:
            setor = input('Digite o setor do(s) funcionário(s): ').strip().lower()
            print()
            # comparação
            encontrados = [f for f in lista_funcionarios
                           if str(f['setor']).strip().lower() == setor]
            if encontrados:
                for f in encontrados:
                    print(f'id: {f["id"]}')
                    print(f'nome: {f["nome"]}')
                    print(f'setor: {f["setor"]}')
                    print(f'salario: {f["salario"]}')
                    print()
            else:
                print('Nenhum funcionário nesse setor.')

        elif opcao == 4:
            return
        else:
            print('Opção inválida')

def remover_funcionario():
    print('-' * LARGURA)
    print('MENU REMOVER FUNCIONÁRIO'.center(LARGURA, ' '))
    print('-' * LARGURA)
    while True:
        try:
            alvo = int(input('Digite o id do funcionário a ser removido: '))
        except:
            print('Id inválido')
            continue

        for f in lista_funcionarios:
            if f['id'] == alvo:
                lista_funcionarios.remove(f)
                print('Funcionário removido com sucesso!')
                return

        print('Id não encontrado, tente novamente.')

# menu principal
while True:
    print('-' * LARGURA)
    print('MENU PRINCIPAL'.center(LARGURA, ' '))
    print('-' * LARGURA)
    print('Escolha a opção desejada:')
    print('1 - Cadastrar Funcionário')
    print('2 - Consultar funcionário(s)')
    print('3 - Remover Funcionário')
    print('4 - Sair')
    try:
        escolha = int(input('>> '))
    except:
        print('Opção inválida')
        continue

    if escolha == 1:
        cadastrar_funcionario(id_global)
        id_global += 1  # incremento fica no main mesmo
    elif escolha == 2:
        consultar_funcionarios()
    elif escolha == 3:
        remover_funcionario()
    elif escolha == 4:
        break
    else:
        print('Opção inválida')
