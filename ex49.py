# tabuada usando laços de repetição
n = (int (input ('digite um numero de qual tabuada quer descobrir:')))
for c in range(10,0,-1):
    t= (n*c)
    print('{}x{}={}'.format(n, c, t))
print ('fim')

