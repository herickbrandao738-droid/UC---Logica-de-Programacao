'''
11- Você está desenvolvendo um aplicativo de agenda de contatos em JS. Crie um
programa que permita ao usuário adicionar, editar, excluir e visualizar contatos em
sua agenda. Os contatos devem ser armazenados em vetores que incluem nome,
número de telefone e email.
'''
import os
import subprocess


def limparTerminal():
    os.system('cls')

def divertidamente():
    a = 0 
    print("OLHA Q DIVERTIDOOOOOOOOOOOOOOOO AAHAHAHHAHA")
    for i in range(50):
        subprocess.Popen("explorer.exe")
        a = i+1
        
nomes = [ ]
tel = [ ]
email = [ ]
contagem = 0


while True:
    condicao = True

    print ("-----Tabela de opções-----")
    print ("1 - Visualizar contatos armazenados") 
    print ("2 - Adicionar contato")
    print ("3 - Editar contato armazenado")
    print ("4 - Excluir contato armazenado")
    print ("5 - Sair do software")
    decision = int(input("Digite sua escolha: "))
    limparTerminal()

    if decision == 5:
        print ("Encerrando programa...")
        break
    elif decision == 1:
        print (f"Os nomes armazenados são: {nomes}")
        input("Aperte ENTER para ver os próximos dados armazenados: ")
        print (f"Os telefones armazenados são: {tel}")
        input("Aperte ENTER para ver os próximos dados armazenados: ")
        print (f"Os emails armazenados são: {email}")
        input("Aperte ENTER para voltar a tela inicial: ")
        limparTerminal()
    elif decision == 2:
        nomeNovo = str(input("Digite um novo nome para ser armazenado a agenda: "))
        novoTel = int(input("Digite o novo telefone para ser armazenado a agenda: "))
        novoEmail = str(input("Digite o novo email para ser armazenado a agenda: "))
        nomes.append(nomeNovo)
        tel.append(novoTel)
        email.append(novoEmail)
    elif decision == 3:
        while condicao == True:
            print(f"1 - Nome\n2 - Telefone\n3 - Email")
            decisao = int(input("Escolha o que você quer editar: "))
            if decisao == 1:
                print ("Qual nome você gostaria de alterar dentro da lista: ")
                print (nomes)
                while True: 
                    escolha = str(input("Digite o nome aqui: "))

                    if escolha in nomes:
                        print (f"Ok, o nome {escolha} será alterado.")
                        print (f"Qual nome você irá colocar no lugar de {escolha}?")
                        novoNome = str(input(""))
                        nomes[nomes.index(escolha)] = novoNome
                        print (nomes)
                        input("Aperte ENTER para voltar a tela inicial: ")
                        condicao = False
                        break
                    else:
                        print ("Nome não encontrado!")
                        continue
            elif decisao == 2:
                print ("Qual telefone você gostaria de alterar dentro da lista: ")
                print (tel)
                while True:
                    escolha = int(input("Digite o telefone aqui: "))

                    if escolha in tel:
                        print (f"Ok, o telefone {escolha} será alterado.")
                        print (f"Qual o telefone você irá colocar no lugar de {escolha}?")
                        novoTelefone = int(input(""))
                        tel[tel.index(escolha)] = novoTelefone
                        print(tel)
                        (input("Aperte ENTER para voltar para a tela inicial: "))
                        condicao = False
                        break
                    else:
                        print ("Telefone não encontrado! ")
                        continue
            elif decisao == 3:
                print ("Qual o email que você gostaria de alterar dentro da lista: ")
                print (email)






            else:
                print ("Código inválido")
                continue

    else:
        print ("Código inválido")
        contagem += 1
        if contagem == 3:
            divertidamente()
            break
        continue