import random

# Variáveis

modoDeJogo = 0
hp1 = 1
hp2 = 1
hp3 = 1

# Defs 
def jogadoresIniciais ():
    decision = str(input("Existem mais jogadores? (S/N): "))
    decisionminuscula = decision.lower()

    if decisionminuscula == "n":
        print ("Ok, vamos iniciar o jogo!")
        modoDeJogo = 1
        return modoDeJogo
    elif decisionminuscula == "s":
        jogador3 = str(input("Nome do jogador 3: "))
        modoDeJogo = 2
        return modoDeJogo
    else:
        print ("Letra inválida inválido!")

def sorteador():
    balas = [0, 0, 0, 0, 0, 0, 0, 0, 0 ,0 , 0, 1]
    posicao = random.randint(0, len(balas) -1)
    matadora = balas[posicao]

def jogada1():
    for i in range (10000000):
        rodada = 0
        print (f"RODADA {rodada}!")
        print (f"{jogador1} faça sua escolha: ")
        print ("1 - Atirar em si mesmo")
        print ("2 - Atirar em alguém")
        print ("3 - Pular vez")
        decisao = int(input("Escolha: "))
        rodada += 1

def jogada2():
    for i in range (10000000):
        rodada = 0
        print (f"RODADA {rodada}!")
        print (f"{jogador1} faça sua escolha: ")
        print ("1 - Atirar em si mesmo")
        print ("2 - Atirar em alguém")
        print ("3 - Pular vez")
        decisao = int(input("Escolha: "))
        rodada += 1

def jogada3():
    for i in range (10000000):
        rodada = 0
        print (f"RODADA {rodada}!")
        print (f"{jogador1} faça sua escolha: ")
        print ("1 - Atirar em si mesmo")
        print ("2 - Atirar em alguém")
        print ("3 - Pular vez")
        decisao = int(input("Escolha: "))
        rodada += 1

# Início do Jogo 
print ("---- JOGUINHO EDUCATIVO -----")

jogador1 = str(input("Nome do jogador 1: "))
jogador2 = str(input("Nome do jogador 2: "))

jogadoresIniciais()

if modoDeJogo == 1:
    print ("O jogo é simples, vocês possuem uma pistola, ela possui 12 balas.")
    print ("Dentre essas balas, apenas uma é verdadeira.")
    print ("Vocês possuem apenas duas ações fixas:")
    print ("Atirar em alguém, ou atirar em si mesmos")
    print ("Porém quando o jogo inicia vocês possuem um pulo da vez.")
    print ("Se você escolher pular uma vez agora, você perde esse pulo e em seguida, é obrigado a fazer algo em sua rodada.")
    print ("Está pronto? Não que isso seja uma escolha, vamos começar!")
else:
    print ("O jogo é simples, vocês possuem uma pistola, ela possui 12 balas.")
    print ("Dentre essas balas, apenas duas são verdadeiras.")
    print ("Vocês possuem apenas duas ações fixas:")
    print ("Atirar em alguém, ou atirar em si mesmos")
    print ("Porém quando o jogo inicia vocês possuem um pulo da vez.")
    print ("Se você escolher pular uma vez agora, você perde esse pulo e em seguida, é obrigado a fazer algo em sua rodada.")
    print ("Está pronto? Não que isso seja uma escolha, vamos começar!")
