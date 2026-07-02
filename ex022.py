nl=str(input('digite seu nome completo:').strip())
nmai=nl.upper()
nmin=nl.lower()
print ('seu nome letras maiusculas {}:'.format(nmai)) #com letras maiusculas
print ('seu nome letras minusculas {}:'.format(nmin)) #com letras minusculas
print ('Seu nome tem:{} letras'.format(len(nl)-nl.count(' ')))
nl1=nl.split()
print ('seu primeiro nome é {} e tem {} letras'.format(nl1[0].capitalize(),len(nl1[0])))


