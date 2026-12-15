'''
8- Dado um array com números positivos e negativos, crie um novo array contendo
apenas os números negativos, mas com seus sinais invertidos (multiplicando-os por
-1).
'''

import random
positivo = 0

negativosPositivos = [ ]
negativos = [ ]

for i in range (25):
    num = random.randint(-100, 100)
    negativosPositivos.append (num)

for i in negativosPositivos:
    if i < 0:
        positivo = abs(i)
        negativos.append(positivo)

print (negativos)