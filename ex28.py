#número aleatório entre 0 e 5
from random import randint
from time import sleep
nc = int(input('Qual número a maquina vai escolher? '))
nc1=randint(1,5)
print ('processando...')
sleep(1)
print ('o número sorteado foi: {}'.format(nc1))
if nc == nc1:
    print ('Parabéns você acertou :)')
else:
    print ('Você errou :(')