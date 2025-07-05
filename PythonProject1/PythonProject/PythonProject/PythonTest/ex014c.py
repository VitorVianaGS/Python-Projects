n = 1
par = impar = 0
while n != 0:   # 0 é a flag de saida
    n = int(input('Digite um valor: '))
    if n != 0:                # O bloco só funcionará se essa condição for verdadeira, serve para não contar o 0 como parte do resultado
        if n % 2 == 0:
            par += 1
        else:
            impar += 1
print(f'Você digitou {par} números pares e {impar} números ímpares')