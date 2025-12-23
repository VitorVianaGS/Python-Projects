# Lista

# Dada uma lista contendo as notas de alunos em uma disciplina, escreva uma expressão para:
#   notas = [9, 7, 7, 10, 3, 9, 6, 6, 2]

# a) Encontrar quantos alunos tiraram nota 7.
# b) Alterar a útima nota para 4.

notas = [9,7,7,10,3,9,6,6,2]
print(notas) # notas original.

print(notas.count(7)) # Quantos alunos tiraram 7.

notas[-1] = 4 # Alterando a última nota.
print(notas) # Nota alterada.