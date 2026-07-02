#emprestimo bancário
print ('*       Simulador de emprestimos         *')
print('             Dados necessáros:'             )
vc=float(input('Qual o valor da casa?'))
s=float(input('Qual o seu salario?'))
qa=float(input('Em quantos anos deseja pagar?'))
nm=(qa*12)
vm= (vc/nm)
print ('O número de parcelas serão:{:.0f}'.format (nm))
if qa>50:
    print ('50 anos é o máximo de tempo ofertado para paracelas de emprestimos')
if vm<(s/100)*30:
    print ('Emprestimo aprovado, sua parcela será de:{:.0f} vezes de {:.0f}'.format(nm,vm))
else:
    print ('Emprestimo negado')
