# O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalho dos alunos.
# Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.
import random

n1 = str(input('Nome do aluno 1: '))
n2 = str(input('Nome no aluno 2: '))
n3 = str(input('Nome do aluno 3: '))
n4 = str(input('Nome do aluno 4: '))

lista = [n1, n2, n3, n4]
es = random.sample(lista, k = 4) # aqui 'k = 4' significa a quantidade de itens da lista a serem utilizadas

print(f'A ordem de apresentação é: {es}')
