'''
2.	Desenvolver uma estrutura modular com uma função que recebe através de parâmetro um número inteiro e 
retorna um valor booleano indicando se o número é par ou não.
'''
def booleano (valor):
    if valor % 2 == 0:
        print (True)
    else:
        print (False)
booleano(int(input("Digite um número inteiro: ")))