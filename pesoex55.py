#pesos
pesos=[]
for c in range(1,6):
    peso=float(input('Digite um peso: '))
    pesos.append(peso)
print (f'{max(pesos)}')
print (f'{min(pesos)}')
