'''from random import shuffle
nomes = [(input('nome 1:')),(input('nome 2:')),(input('nome 3:')),(input('nome 4:'))]
shuffle(nomes)
print('A ordem de apresentação vai ser:{}'.format(nomes))'''
from random import shuffle
n1=str(input("nome 1:"))
n2=str(input("nome 2:"))
n3=str(input("nome 3:"))
n4=str(input("nome 4:"))
lista=[n1,n2,n3,n4]
shuffle(lista)
print ('lista:{}'.format (lista))