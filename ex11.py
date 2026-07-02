print ('Quanto de tinta preciso para pintar uma parede, 1L rende 2m²')
n1= float (input('Quantos metros de altura tem a parede ?'))
n2= float (input('Quantos metros de largura tem a parede ?'))
n3= n1*n2
n4= n3*2
n5= n4/3.6
n6=n4//.9
print ('Você tem {:.3f}M² de parede, então precisará comprar {:.2f}Litros de tinta'.format (n3,n4))
print ('\033[1;30;46mRecomendamos comprar {:.3f} galões de tinta de 3,6l\033[m'.format(n5))
