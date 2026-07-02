#estrutura condicional
'''nome=str(input('qual é seu nome?'))
if nome == 'vinicius':
    print ('que nome lindo você tem.')
else:
    print ('seu nome é tão normal.')
print ('bom dia, {}!'.format(nome))'''

n1=float(input('digite uma nota: '))
n2=float(input('digite outra nota: '))
n3=float(input('digite outra nota: '))
m=(n1+n2+n3)/3
print ('a sua média foi de: {:.2f}'.format(m))
if m>= 6 :
    print ('parabéns, APROVADO')
else:
    print ('Sua nota não atingiu a média, REPROVADO')
