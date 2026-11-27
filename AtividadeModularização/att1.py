'''
1.	Desenvolver uma estrutura modular com um procedimento que recebe através de parâmetro um número 
inteiro e apresenta a tabuada deste número. 
'''

def tabuada (num1):
    for i in range (0, 10):
        print (f"{num1} X {i+1} = {num1*(i+1)}")

while True:
    tabuada (int(input("Digite um número: ")))