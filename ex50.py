#soma de numeros pares
s=0
for c in range(1,7):
    n = int (input ('Digite um numero: '))
    if n%2 == 0:
        s += n
print('A somatória dos números pares é:{}'.format(s))
