#aumento
s=float(input('Digite seu salário: '))
if s <=1250:
    print ('seu salário com aumento de 15% será {}'.format(s+(s*15/100)))
else:
    print ('seu salário com aumento de 10% será {}'.format(s+(s*10/100)))