'''
6- Crie um programa que gere um vetor com 100 números inteiros aleatórios entre 1
e 1000. Calcule a média desses números.
'''

import random

nums = [ ]

for i in range (100):
    num = random.randint(1, 100)
    nums.append(num)
print (f"A lista de números sorteados é: {nums}.")
print (f"A média entre esses números foi: {sum(nums) / len(nums)}.")