'''
10- Leia nomes de pessoas com seus respectivos telefones, sendo a quantidade
determinada pelo usuário. Em seguida, pergunte ao usuário qual o nome que ele
deseja consultar o telefone. Após sua resposta, exiba o telefone da pessoa
procurada.
Informe também se o nome é inexistente
'''

nomes = []
telefones = []

qtd = int(input("Digite quantos nomes você gostaria de adicionar: "))
for i in range (qtd):
    nome = str(input(f"Digite o nome da {1+i}ºpessoa: "))
    telefone = str(input(f"Digite o telefone da {1+i}ºpessoa: "))
    nomes.append (nome)
    telefones.append (telefone)

while True:
    print ("----- DECISÃO -----")
    print ("1- Analisar se telefone está cadastrado")
    print ("2- Sair")
    decision = int(input("Escolha: "))

    if decision == 2:
        break
    elif decision == 1:
        name = str(input("Digite o nome da pessoa que deseja procurar: "))

        if name in telefones:
            posicao = nomes.index(name)
            print(telefones[posicao])
        else:
            print("Não encontrado")