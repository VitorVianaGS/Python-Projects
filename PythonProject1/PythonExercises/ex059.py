# Crie um programa que leia dois valores e mostre um menu na tela:

# [1]somar
# [2]multiplicar
# [3]maior
# [4]novos números
# [5]sair do programa

# Seu programa deverá realizar a operação solicitada em cada caso.
from time import sleep
calc = False
pri_num = int(input('Digite o primeiro valor: '))
seg_num = int(input('Digite o segundo valor: '))
while not calc:
    print('   [ 1 ] Somar\n'
          '   [ 2 ] Multiplicar\n'
          '   [ 3 ] Maoir\n'
          '   [ 4 ] Novos números\n'
          '   [ 5 ] Sair do programa')
    escolha = int(input('>>> Qual é sua escolha? '))
    if escolha < 1 or escolha > 5:
        print('Opção inválida, escolha outra opção!')
        print('=-' * 20)
    elif escolha == 1:
        soma = pri_num + seg_num
        print(f'A soma entre {pri_num} e {seg_num} é igual a {soma}.')
        print('=-' * 20)
    elif escolha == 2:
        multi = pri_num * seg_num
        print(f'A multiplicação entre {pri_num} e {seg_num} é {multi}')
        print('=-' * 20)
    elif escolha == 3:
        if pri_num > seg_num:
            print(f'Entre {pri_num} e {seg_num} o maior é {pri_num}')
            print('=-' * 20)
        else:
            print(f'Entre {pri_num} e {seg_num} o maior é {seg_num}')
            print('=-' * 20)
    elif escolha == 4:
        print('=-' * 20)
        print('Informe os números novamente:')
        pri_num = int(input('Primeiro valor: '))
        seg_num = int(input('Segundo valor: '))
        print('=-' * 20)
    elif escolha == 5:
        print('Finalizando...')
        print('=-' * 20)
        sleep(2)
        print('Fim do programa! Obrigado, volte sempre!')
        calc = True

# Fiz SOZINHO... SEM GPT E SEM VER A RESPOSTA!!!