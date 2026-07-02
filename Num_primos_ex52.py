#numeros primos
n=int(input('Digite um numero inteiro qualquer: '))
total=0
for c in range(1,n+1):
    if n % c == 0:
        total+=1
if total==2:
    print ('primo')
else:
    print ('não é primo')
