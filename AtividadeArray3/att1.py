'''
1 - Faça um programa que receba a temperatura média de cada mês do ano e
armazene-as em um vetor. Calcule e mostre a maior e a menor temperatura do ano
e em que mês elas ocorreram (mostrar o mês por extenso: 1- Janeiro, 2 –
Fevereiro). Desconsidere empates.
'''

tempAno = [ ]

temp1 = float(input("Digite a temperatura do mês de Janeiro (1): "))
tempAno.append(temp1)

temp2 = float(input("Digite a temperatura do mês de Fevereiro (2): "))
tempAno.append(temp2)

temp3 = float(input("Digite a temperatura do mês de Março (3): "))
tempAno.append(temp3)

temp4 = float(input("Digite a temperatura do mês de Abril (4): "))
tempAno.append(temp4)

temp5 = float(input("Digite a temperatura do mês de Maio (5): "))
tempAno.append(temp5)

temp6 = float(input("Digite a temperatura do mês de Junho (6): "))
tempAno.append(temp6)

temp7 = float(input("Digite a temperatura do mês de Julho (7): "))
tempAno.append(temp7)

temp8 = float(input("Digite a temperatura do mês de Agosto (8): "))
tempAno.append(temp8)

temp9 = float(input("Digite a temperatura do mês de Setembro (9): "))
tempAno.append(temp9)

temp10 = float(input("Digite a temperatura do mês de Outuburo (10): "))
tempAno.append(temp10)

temp11 = float(input("Digite a temperatura do mês de Novembro (11): "))
tempAno.append(temp11)

temp12 = float(input("Digite a temperatura do mês de Dezembro (12): "))
tempAno.append(temp12)

maiorTemp = max(tempAno)
posicao = tempAno.index(maiorTemp)

if posicao == 0:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Janeiro")
elif posicao == 1:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Fevereiro")
elif posicao == 2:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Março")
elif posicao == 3:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Abril")
elif posicao == 4:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Maio")
elif posicao == 5:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Junho")
elif posicao == 6:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Julho")
elif posicao == 7:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Agosto")
elif posicao == 8:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Setembro")
elif posicao == 9:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Outubro")
elif posicao == 10:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Novembro")
elif posicao == 12:
    print (f"A maior temperatura que ocorreu foi {max(tempAno)} e ela aconteceu no mês de Dezembro")

menorTemp = min(tempAno)
posicao2 = tempAno.index(menorTemp)

if posicao2 == 0:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Janeiro")
elif posicao2 == 1:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Fevereiro")
elif posicao2 == 2:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Março")
elif posicao2 == 3:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Abril")
elif posicao2 == 4:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Maio")
elif posicao2 == 5:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Junho")
elif posicao2 == 6:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Julho")
elif posicao2 == 7:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Agosto")
elif posicao2 == 8:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Setembro")
elif posicao2 == 9:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Outubro")
elif posicao2 == 10:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Novembro")
elif posicao2 == 11:
    print (f"A menor temperatura que ocorreu foi {min(tempAno)} e ela aconteceu no mês de Dezembro")