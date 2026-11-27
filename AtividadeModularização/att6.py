'''
6.	Baseie-se na série de Fibonacci formada pela sequência: 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, etc. 
Desenvolver uma estrutura modular com uma função que recebe através de parâmetro um número indicando a 
posição do termo e retorna o valor correspondente na sequência de Fibonacci.
'''

def fibonacci (posicao):
    proporcao = 1.618034**(posicao)
    numero = proporcao / 2.2360679775
    numero2 = round(numero)
    print(numero2)
fibonacci (int(input("Digite um número: ")))