# Desenvolva uma lógica que leia o peso e a altura de uma pessoa,
# Calcule o seu IMC e mostre seu status, de acordo com a tabela abaixo:

# Abaixo de 18.5: Abaixo do peso
# Entre 18.5 e 25: Peso ideal
# Entre 25 e 30: Sobrepeso
# entre 30 e 40: Obesidade
# Acima de 40: Obesidade Mórbida

peso = float(input('Qual é o seu peso: '))
altura = float(input('Qual é a sua altura: '))
imc = peso / (altura * altura)

print(f'O IMC dessa pessoa é de {imc:.1f}')

if imc <= 18.5:
    print('Está ABAIXO do peso')
elif imc <= 25:
    print('Está no peso ideal, Parabéns!')
elif imc <= 30:
    print('Está ACIMA do peso')
elif imc <= 40:
    print('Esta OBESO(A)')
else:
    print('Está em OBESIDADE MORBIDA, CUIDADO!')
