'''
2 - Determinada empresa vende 10 artigos diferentes. Para cada artigo, a empresa
o identifica com um código numérico e o preço de venda. Faça um algoritmo para ler
os 10 artigos e exibir o código e o preço dos 3 artigos mais caros da empresa.

'''

precos = []
codigo = []

for i in range (5):
    cod = int(input("Digite o código do item: "))
    codigo.append(cod)
    valor = float(input("Digite o valor: "))
    precos.append(valor)

maiorPrecos = []
codMaior = []

for i in range (3):
    maior1 = precos.pop(precos.index(max(precos)))
    maiorPrecos.append (maior1)
    maior2 = codigo.pop(precos.index(max(precos)))
    codMaior.append (maior2)

print (f"Os maiores valores encontrados foram: {maiorPrecos}")
print (F"E estão respectivamente nas posições: {codMaior}")