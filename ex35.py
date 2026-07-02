#formação de triangulo
r1=float(input('Digite uma medida: '))
r2=float(input('Digite uma medida: '))
r3=float(input('Digite uma medida: '))
if r1+r2>r3 and r1+r3>r2 and r2+r3>r1:
    print ('Essas medidas podem formar um triangulo :)')
else:
    print ('Essas medidadas não formam um triangulo:')