'''
1. Desenvolva uma estrutura modular com uma função que recebe através de parâmetro uma cadeia de caracteres e
retorna verdadeiro se “todos” os caracteres alfabéticos da cadeia são minúsculos e falso caso contrário.
'''

letras = [ ]
def minusculos(decision, caractere):
    while True:
        print ("---------TABELA DE MAIÚSCULOS E MINÚSCULOS---------")
        print ("1 - Adicionar letra")
        print ("2 - Ver se todas as letras são minúsculas")
        print ("3 - Sair")
        decision = int(input("Escolha uma opção: "))
        if decision == 3:
            break
        elif decision == 2:
            resultado = all(caractere.islower() for caractere in letras)   
            print (resultado)
        elif decision == 1:
            caractere = str(input("Digite uma letra: "))
            letras.append(caractere)
        else:
            print ("Opção inválida")
minusculos(decision =(), caractere=())