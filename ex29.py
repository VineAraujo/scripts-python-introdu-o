#simulador de radar
import math
v=float(input('Qual a velocidade do carro em km/h?'))
if v>=100:
    m=(v-80)*7
else:
    m=(v%10)*7
print ('A velocidade maxima dessa via é de 80km/h')
if v<=80:
    print ('Você estava a {:0f} km/h fique tranquilo você não será autuado'.format(v))
else:
    print ('Seu veiculo transitou a {:.0f} km/h, a multa nesse caso é de R$130,00 + R$7,00 por km acima da velociade'.format(v))
    print ('Você deve pagar um total de R${:.2f}'.format(130+m))
