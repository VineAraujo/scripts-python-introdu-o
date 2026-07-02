#programa que leia o menor e maior número
n1=int(input('Digite um número: '))
n2=int(input('Digite outro número: '))
n3=int(input('Digite outro número: '))
#número menor
menor=n1
maior=n2
if n2<n3 and n2<n1:
    menor=n2
if n3<n2 and n3<n1:
    menor=n3
#número maior
if n1>n2 and n1>n3:
    maior=n1
if n3>n1 and n3>n2:
    maior=n3
print ('Entre esses números o menor é {} e o maior é {}'.format(menor,maior))
