# 10 primeiros números de uma P.A
a1 =int (input ('Digite o primeiro termo: '))
R  =int (input ('Digite a razao: '))
termo=int(input ('Quantos termos deseja mostrar: '))
for c in range(a1,a1+termo*R, R):
    print (c)
    s=((a1+c)/2)*termo
print (s)
