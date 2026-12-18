'''
1- Balanceamento Dinâmico de Linha de Produção
Uma linha tem 5 estações.
Cada estação:
Recebe peças
Processa no máximo X por ciclo
Pode quebrar se operar acima de 90% da capacidade por 5 ciclos seguidos
Regras:
Peças não processadas acumulam
Se uma estação quebra:
Toda a linha para
Produção continua até:
Meta diária atingida
Ou falha estrutural
Exibir:
Produção total
Estação que falhou (se houver)
Ciclos executados
'''

import random

estacao1 = int(input("Digite a capacidade máxima da estação 1: "))
estacao2 = int(input("Digite a capacidade máxima da estação 2: "))
estacao3 = int(input("Digite a capacidade máxima da estação 3: "))
estacao4 = int(input("Digite a capacidade máxima da estação 4: "))
estacao5 = int(input("Digite a capacidade máxima da estação 5: "))
metaDiaria = int(input("Digite a meta do dia: "))
pecas1 = 0
pecas2 = 0
pecas3 = 0
pecas4 = 0
pecas5 = 0
sobrecarga1 = 0
sobrecarga2 = 0
sobrecarga3 = 0
sobrecarga4 = 0
sobrecarga5 = 0
processadas1 = 0
processadas2 = 0
processadas3 = 0
processadas4 = 0
processadas5 = 0
ciclo = 0
producaoTotal = 0
falha = 0
estacaoQuebrada = ""

while producaoTotal < metaDiaria:
    qtd = int(input("\nDigite a quantidade de peças recebidas neste ciclo: "))
    if qtd < 0:
        print("Quantidade inválida!")
        continue
    ciclo += 1
    pecas1 += qtd
    if pecas1 > estacao1:
        processadas1 = estacao1
    else:
        processadas1 = pecas1
    if processadas1 > estacao1 * 0.90:
        sobrecarga1 += 1
    else:
        sobrecarga1 = 0
    if sobrecarga1 >= 5:
        numAleatorio = random.randint(1, 100)
        if numAleatorio >= 51:
            falha = 1
            estacaoQuebrada = "Estação 1"
        else:
            sobrecarga1 = 0
    if falha == 0:
        pecas1 -= processadas1
        pecas2 += processadas1
        if pecas2 > estacao2:
            processadas2 = estacao2
        else:
            processadas2 = pecas2
        if processadas2 > estacao2 * 0.90:
            sobrecarga2 += 1
        else:
            sobrecarga2 = 0
        if sobrecarga2 >= 5:
            numAleatorio = random.randint(1, 100)
            if numAleatorio >= 51:
                falha = 1
                estacaoQuebrada = "Estação 2"
            else:
                sobrecarga2 = 0
    if falha == 0:
        pecas2 -= processadas2
        pecas3 += processadas2
        if pecas3 > estacao3:
            processadas3 = estacao3
        else:
            processadas3 = pecas3
        if processadas3 > estacao3 * 0.90:
            sobrecarga3 += 1
        else:
            sobrecarga3 = 0
        if sobrecarga3 >= 5:
            numAleatorio = random.randint(1, 100)
            if numAleatorio >= 51:
                falha = 1
                estacaoQuebrada = "Estação 3"
            else:
                sobrecarga3 = 0
    if falha == 0:
        pecas3 -= processadas3
        pecas4 += processadas3
        if pecas4 > estacao4:
            processadas4 = estacao4
        else:
            processadas4 = pecas4
        if processadas4 > estacao4 * 0.90:
            sobrecarga4 += 1
        else:
            sobrecarga4 = 0
        if sobrecarga4 >= 5:
            numAleatorio = random.randint(1, 100)
            if numAleatorio >= 51:
                falha = 1
                estacaoQuebrada = "Estação 4"
            else:
                sobrecarga4 = 0
    if falha == 0:
        pecas4 -= processadas4
        pecas5 += processadas4
        if pecas5 > estacao5:
            processadas5 = estacao5
        else:
            processadas5 = pecas5
        if processadas5 > estacao5 * 0.90:
            sobrecarga5 += 1
        else:
            sobrecarga5 = 0
        if sobrecarga5 >= 5:
            numAleatorio = random.randint(1, 100)
            if numAleatorio >= 51:
                falha = 1
                estacaoQuebrada = "Estação 5"
            else:
                sobrecarga5 = 0
    if falha == 0:
        pecas5 -= processadas5
        producaoTotal += processadas5
        if producaoTotal > metaDiaria:
            producaoTotal = metaDiaria
        print(f"\nCiclo {ciclo} finalizado!")
        print(f"Produção total: {producaoTotal}/{metaDiaria}")
    else:
        print("\nToda a linha foi interrompida!")
        break

print(f"Produção total: {producaoTotal}")
print(f"Ciclos executados: {ciclo}")

if falha == 1:
    print(f"Estação que falhou: {estacaoQuebrada}")
else:
    print("Estação que falhou: Nenhuma")
    print("Meta diária atingida!")
