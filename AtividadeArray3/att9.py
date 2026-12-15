'''
9 -Faça um programa que leia 10 números inteiros, armazene-os em um vetor,
solicite um valor de referência inteiro e:
a) imprima os números do vetor que são maiores que o valor referência
b) retorne quantos números armazenados no vetor são menores que o valor de
referência
c) retorne quantas vezes o valor de referência aparece no vetor
'''

nums = [ ]
maiores = [ ]
menores = [ ]
aparece = 0

for i in range (10):
    num = int(input("Digite um número inteiro: "))
    nums.append(num)

ref = int(input("Digite um número de referência: "))

for i in nums:
    if i > ref:
        maiores.append(i)

for i in nums: 
    if i < ref:
        menores.append(i)

for i in nums:
    if i == ref:
        aparece += 1

print (f"Os números que são maiores que {ref} são: {maiores}")
print (f"Os números que são menores que {ref} são: {menores}")
print (f"Existem {aparece} números que são iguais a {ref}")