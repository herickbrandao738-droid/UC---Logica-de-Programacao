matriz = [ ]
for linha in range(4):
    linhaNova = [ ]
    for coluna in range (4):
        valor = int(input("Digite um número: "))
        linhaNova.append(valor)
matriz.append(linhaNova)

for i in range (4):
    print (matriz[i])