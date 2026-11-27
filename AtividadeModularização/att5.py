'''
5.	Desenvolver uma estrutura modular com uma função que recebe através de parâmetro um número inteiro e 
retorna o fatorial deste número.
'''

def fatorial (valor):
    resultado = valor
    for i in range (valor-1, 0, -1):
        print (f"{resultado} X {i} = {resultado*i}")
        resultado = resultado*i
fatorial (int(input("Digite um valor: ")))