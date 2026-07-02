#base de conversão
bd=int(input('Digite um número inteiro:'))
bi=bin(bd)
oc=oct(bd)
h=hex(bd)
print ('Em binario seu número fica:{}'.format(bi[2:]))
print ('Em octal:{}'.format(oc[2:]))
print ('Em hexadecimal:{}'.format(h[2:]))
