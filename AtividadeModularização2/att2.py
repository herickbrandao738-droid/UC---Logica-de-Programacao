'''
2. Desenvolva uma função que recebe através de parâmetros, duas cadeias de caracteres e retorna verdadeiro 
se as cadeias são iguais e falso caso contrário. Obs. fazer comparações “caractere por caractere” até 
definir o valor de retorno.
'''

lista1 = [ ]
lista2 = [ ]
def igual (caractere1, caractere2, decision):
    while True:
        print ("----------CARACTERES----------")
        print("1 - Adicionar letra")
        print("2 - Verificação de igualdade: ")
        print("3 - Sair")
        decision = int(input("Digite uma opção: "))
        if decision == 3:
            break
        elif decision == 1:
            caractere1 = str(input("Digite o primeiro caractere: "))
            caractere2 = str(input("Digite o segundo caractere: "))
            lista1.append(caractere1)
            lista2.append(caractere2)
        elif decision == 2:
            for i in range (len(lista1)):
                letra1 = lista1.index(caractere1)
                for i in range (len(lista2)):
                    letra2 = lista1.index(caractere2)
                    if letra1 == letra2:
                        print(True)
                    else:
                        print(False)
        else:
            print("Opção inválida ")

igual (caractere2=(), caractere1=(), decision=())