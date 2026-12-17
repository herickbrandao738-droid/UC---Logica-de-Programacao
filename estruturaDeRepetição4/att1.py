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

estacao1 = 0
estacao2 = 0
estacao3 = 0
estacao4 = 0
estacao5 = 0
ciclo = 0
metaDiaria = 0
quebrar = 0


max1 = int(input("Digite a capacidade máxima da estação 1: "))
max2 = int(input("Digite a capacidade máxima da estação 2: "))
max3 = int(input("Digite a capacidade máxima da estação 3: "))
max4 = int(input("Digite a capacidade máxima da estação 4: "))
max5 = int(input("Digite a capacidade máxima da estação 5: "))
metaDiaria = int(input("Digite a meta diária da estação 5: "))

estacao1 = max1
estacao2 = max2
estacao3 = max3
estacao4 = max4
estacao5 = max5

while True:
    qtd = int(input("Digite a quantidade de peças que foram produzidas no ciclo atual: "))
