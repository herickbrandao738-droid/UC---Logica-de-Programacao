'''
7- Crie um array de números e solicite ao usuário um número. Verifique se esse
número existe no array e, em caso afirmativo, exiba a posição onde ele está
localizado.
'''

import random

nums = [ ]

for i in range (10):
    num = random.randint(1, 100)
    nums.append (num)

print(nums)
numNovo = int(input("Digite um número para ver se ele está no array: "))
 
print (f"O número {numNovo} está na posicao {nums.index(numNovo)}")