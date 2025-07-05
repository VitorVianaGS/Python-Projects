# Faça um programa que leia o nome completo de uma pessoa, e mostre separadamente o primeiro e o último nome dela:
# Ex: Ana Maria de Souza
# Primeiro nome: Ana
# Último nome: Souza

nome = str(input('Digite seu nome completo: ')).strip().lower()

print(f'Seu primeiro nome é {nome.split()[0]}\n'
      f'Seu último nome é {nome.split ()[-1]}')
