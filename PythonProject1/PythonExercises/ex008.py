# Escreva um programa que leia um valor em metros e o
# exiba convertido em centimetros e milimetros

m = int(input('Digite quantos metros: '))
mm = m * 1000
cm = m * 100
dm = m * 10
dam = m / 10
hm = m / 100
km =  m / 1000

print(f'A medida de {m}mts corresponde a:\n{mm} milímetros\n{cm} centimetros\n{dm} decimetro\n{dam} decâmetro\n{hm} hectômetro\n{km} kilometros')

#print(f'A medida de {m}mts corresponde a:\n{mm * 1000} milímetros\n{cm * 100} centimetros\n{dm * 10} decimetro\n{dam / 10} decâmetro\n{hm / 100} hectômetro\n{km / 1000} kilometros')
#print(f'{m} Metros\n{m*100} Centimetros\n{m*1000} Milimetros')
