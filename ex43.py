#imc
peso=float(input('Qual é o seu peso?'))
altura= float(input('Qual é a sua altura?'))
imc= peso / (altura ** 2)
print ('Com {} kg e {} de altura seu imc será de {}'.format(peso,altura,imc))
if imc <= 18.5:
    print ('magreza')
elif imc < 24.9:
    print ('peso normal')
elif imc < 29.9:
    print ('sobrepeso')
elif imc < 34.9:
    print ('obesidade grau 1')
elif imc < 39.9:
    print ('obesidade grau 2')
elif imc > 40:
    print ('obesidade grau 3')


