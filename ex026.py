nome=input('digite seu nome completo:').upper().strip()
print('o numero de vezes em que a letra {} aparece no texto é de: {} vezes'.format('A',nome.count('A')))
print('a primeira posição em que {} aparece é:{}'.format('A',nome.find('A')+1))
print('a ultima posição em que {} ele aparece é:{}'.format('A',nome.rfind('A')+1))

