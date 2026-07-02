#JOKENPÔ
from random import randint
from time import sleep
print ('=' * 30 ,'JOKENPO', '=' * 30)
print ('VAMOS LÁ')
print ('''
    [ 0 ] Pedra
    [ 1 ] Papel 
    [ 2 ] Tesoura
    ''')
jp=randint(0,2)
opcao=int(input('Digite sua escolha: '))
jogadas=['Pedra','Papel','Tesoura']

if opcao == jp:
    print ('EMPATOU')
elif (opcao == 0 and jp == 2) or\
     (opcao == 1 and jp == 1) or \
     (opcao == 2 and jp == 0):
    print('computador: {}, Você: {} '.format(jp, opcao))
    print ('VOCÊ GANHOU')
else:
    print(f'computador: {jogadas[jp]}', f'Você: {jogadas[opcao]}')
    print ('VOCÊ PERDEU')



