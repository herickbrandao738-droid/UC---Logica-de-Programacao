'''
4.	Desenvolver uma estrutura modular com uma função que recebe através de parâmetro um número inteiro 
que corresponde a um mês do ano e retorna com o nome desse mês. Por exemplo, se o mês enviado for 1 a 
função deverá retorna janeiro, se o mês enviado for 2 a função deverá retornar fevereiro e assim por diante.
'''
def mes ():
    while True:
        valor = int(input("Digite um mês: "))
        if valor == 1:
            print ("Janeiro")
            break
        elif valor == 2:
            print ("Fevereiro")
            break
        elif valor == 3:
            print ("Março")
            break
        elif valor == 4:
            print ("Abril")
            break
        elif valor == 5:
            print ("Maio")
            break
        elif valor == 6:
            print ("junho")
            break
        elif valor == 7:
            print ("Julho")
            break
        elif valor == 8:
            print ("Agosto")
            break
        elif valor == 9:
            print ("Setembro")
            break
        elif valor == 10:
            print ("Outubro")
            break
        elif valor == 11:
            print ("Novembro")
            break
        elif valor == 12:
            print ("Dezembro")
            break
        else:
            print ("Mês inesistente")

mes()