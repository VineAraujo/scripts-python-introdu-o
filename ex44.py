#valor de pagamento
print ('='*30)
print ('=====MAQUININHA=====')
print ('='*30)
valor=float(input('VALOR DE COMPRA EM R$: '))

dinheiroecheque=valor-(valor/100*5)
cartao=valor+(valor/100*5)
cartao2x=valor+(valor/100+10)
carta3x=valor+(valor/100*20)
print('''
 [1] DINHEIRO / PIX
 [2] CARTÃO
 [3] CARTÃO EM 2X
 [4] CARTÃO EM 3X
''')

opcao = int(input('escolha a forma de pagamento:'))
if opcao == 1:
    print ('A VISTA NO DINHEIRO OU CHEQUE FICA: {}'.format(dinheiroecheque))
elif opcao == 2:
    print ('A VISTA NO CARTÃO FICA: {}'.format(cartao))
elif opcao == 3:
    print ('CARTÃO EM 2X FICA: {}'.format(cartao2x))
elif opcao == 4:
    print ('CARTÃO EM 3X FICA: {}'.format(carta3x))


