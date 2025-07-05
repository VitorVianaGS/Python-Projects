# Resolução

peso = float(input('Qual é o seu peso: '))
altura = float(input('Qual é a sua altura: '))
imc = peso / (altura ** 2)

print(f'O IMC dessa pessoa é de {imc:.1f}')

if imc < 18.5:
    print('Está ABAIXO do peso')
elif 18.5 <= imc <= 25:
    print('Está no peso ideal, Parabéns!')
elif 25 <= imc <= 30:
    print('Está ACIMA do peso')
elif 30 <= imc <= 40:
    print('Esta OBESO(A)')
else:
    print('Está em OBESIDADE MORBIDA, CUIDADO!')
