print ('-----Seno cosseno e tangente-----')
'''import math
angulo = float(input('Digite um angulo qualquer:'))
rad=math.radians(angulo)
print ('seno de {} é {:.3f}'.format(angulo,math.sin(rad)))
print ('cosseno de {} é {:.3f}'.format(angulo,math.cos(rad)))
print ('tangente de {} é {:.3f}'.format(angulo,math.tan(rad)))'''

from math import radians, sin, cos, tan
angulo = float(input('digite um angulo qualquer:'))
sen, coss , tang = sin(radians(angulo)), cos(radians(angulo)),tan(radians(angulo))
print ('seno:{:.3f}cosseno:{:.3f}tangente:{:.3f}'.format(sen,coss,tang) )