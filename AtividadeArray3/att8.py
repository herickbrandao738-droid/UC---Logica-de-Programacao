'''
8- Dado um array com números positivos e negativos, crie um novo array contendo
apenas os números negativos, mas com seus sinais invertidos (multiplicando-os por
-1).
'''

import random

negativosPositivos = [-100, 100]
negativos = [ ]

for i in range (25):
    num = random.randint(-100, 100)
    negativosPositivos.append (num)

print(negativosPositivos)

for i in range (len(negativosPositivos)):
    if i < 0:
        