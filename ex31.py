#valor de viagem
v=float(input('Quantos km vai ter a sua viagem?'))
if v<=200:
    v1=v*0.50
    print ('Sua viagem vai custar:R${}'.format(v1))
else:
    v2=v*0.45
    print('Sua viagem vai custar:R${}'.format(v2))