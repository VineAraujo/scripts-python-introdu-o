#maioridade
'''
for c in range(1,8):
    ano = int(input('Qual o ano de nascimento? '))
    idade = 2026-ano
    if idade<18:
        print ('você tem {} anos e'.format(idade),'\033[;34m Ainda não atingiu a maioridade \033[;m')
    else:
        print ('você tem {} anos e'.format(idade),'\033[;31m''Ja atingiu sua maioridade \033[;m')
'''
idades=[]
for c in range(1,8):
    ano = int(input('Qual o ano de nascimento? '))
    idade = 2026-ano
    idades.append(idade)
print ('\nAS IDADES SÃO: ')
for idade in idades:
    if idade > 18:
        print (f'\033[;32m{idade}\033[;m',end=' ')
    else:
        print(f'\033[;31m{idade}\033[m',end=' ')

