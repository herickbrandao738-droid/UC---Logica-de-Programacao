'''
8.	Desenvolver uma estrutura modular com uma função que calcula e retorna o peso ideal, utilizando as 
seguintes fórmulas:
●	Para homens: (72.7 * Alt) - 58;
●	Para mulheres: (62.1 * Alt) - 44.7.
Obs. No corpo do programa principal deve-se obter os dados de entrada: sexo e altura (em metros).
'''

def peso (alt, sex):
    if sex == 1:
        resultado = (72.7 * alt) - 58
    else:
        resultado = (62.1 * alt) - 44.7
    print (resultado)

peso (sex = int(input("Digite 1 - para homem e 2 - para mulher: ")), alt = float(input("Digite sua altura em metros: ")))