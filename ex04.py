from math import floor
from traceback import print_stack

n = (input ('digite um ou palavra valor:'))
print ('É alfa numerico?', n.isalnum())
print ('Está em minusculo ?',n.islower())
print ('É alfabético?',n.isalpha())
print ('Esta em maiusculo?',n.isupper())
print ('Tem decimal?',n.isdecimal())
print ('Tem identificador?',n.isidentifier())
print (n.isascii())
print (n.isprintable())
print ('Está capitalizada?',n.istitle())
print ('Qual o tipo primitivo?', type (n))
