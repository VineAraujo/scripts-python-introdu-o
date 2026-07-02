#alistamento
ano=int(input('Qual o ano de seu nascimento? '))
idade=2026-ano
print ('Que legal, então voce tem {} anos'.format(idade))
if idade>18:
    print ('você ja passou do ano de alistamento')
    print ('A {} anos atras você se alistou?'.format(idade-18))
elif idade<18:
    print ('Você ainda vai ter que se alistar')
    print('Faltam {} anos para o alistamento'.format(18-idade))
else:
    print ('Está no ano em que você deve se alistar')
