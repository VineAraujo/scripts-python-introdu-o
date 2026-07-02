#Classificação
a=int(input('Qual ano o atleta nasceu?'))
i=2026-a
if i<=9:
    print ('mirim')
elif i<=14:
    print ('infantil')
elif i <= 19:
    print('junior')
elif i <=20:
    print('senior')
else :
    print ('master')
