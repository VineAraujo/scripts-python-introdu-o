#avaliando triangulo
m1=float(input('Qual a primeira medida? '))
m2=float(input('Qual a segunda medida? '))
m3=float(input('Qual a terceira medida? '))
l=[m1,m2,m3]
if m1+m2>m3 and m1+m3>m2 and m2+m3>m1:
    print ('Essas medidas podem formar um triangulo :)')
else:
    print ('Essas medidadas não formam um triangulo:')
if m1!=m2!=m3:
    print ('escaleno')
if m1!=m2==m3 or m3!=m2==m1 or m2!=m3==m1:
    print ('isósceles')
if m1==m2==m3:
    print ('Triangulo Equilatero')
