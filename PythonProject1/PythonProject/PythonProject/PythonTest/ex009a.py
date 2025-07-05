# Fatiamento

# frase = 'Curso em video python'

# C  u   r   s   o       e m       V   i   d   e   o       P   y   t   h   o   n
# 0  1   2   3   4   5   6 7   8   9  10  11   12  13  14  15  16  17  18  19  20

# frase[9] vai me mostrar o décimo índice dentro da string, no caso 'V'.
# No python existe diferença entre maiuscula e minuscula.

# frase[9:13] vai me exibir 'Vide' contando a partir do 9 até o 13, mas o último caractere não conta.
# Para exibir 'Video' teria que escrever frase[9:14].
# Em muitas contagens de range o ultimo valor é cortado.

# Se eu escrever frase[9:21] colocando um indice acima da maxima ele vai funcionar e escrever a frase toda,
# mas não é o ideal

# frase[9:21:2] esse terceiro numero acrescentado indica quantas casas o programa vai pular, nesse caso seria:
# 'VdoPtn'

# frase[:5] indica que vai mostrar a frase toda até o indice 5
# Ex: 'Curso'

# frase[15:] contrário ao anterior essa mostra onde a frase começa, mas sem determinar um fim
# Ex: 'Python'

# frase[9::3] indica onde começa, não indica onde termina e determina quantas casas pular.
# Ex: 'VePh'
