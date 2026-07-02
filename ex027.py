nome=str(input('digite seu nome completo:')).strip().title()
print ('seu nome é: {}'.format(nome))
print ('seu primeiro nome é: {}'.format(nome.split()[0].capitalize()))
print('seu ultimo nome é: {}'.format(nome.split()[-1]))