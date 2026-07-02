#verificador de ano bissexto
from datetime import date
ano=(int(input('Digite um ano, para o ano atual digite 0:')))
if ano == 0:
    ano = date.today().year
if(ano % 4 == 0 or ano % 400 == 0 )and (ano % 100 !=0):
    print ('o ano {} é bissexto'.format(ano))
else:
    print ('o ano {} não é bissexto'.format (ano))