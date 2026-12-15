
import random

# Defs
def jogadoresIniciais():
    while True:
        decision = input("Existem mais jogadores? (S/N): ").lower()

        if decision == "n":
            print("Ok, vamos iniciar o jogo!")
            return 1

        elif decision == "s":
            return 2

        else:
            print("Letra inválida!")


def sorteador(balas):
    posicao = random.randint(0, len(balas) - 1)
    matadora = balas.pop(posicao)
    return matadora


def iniciarJogo(jogadores, quantidadeBalas):

    rodada = 1

    balas = [0] * (12 - quantidadeBalas) + [1] * quantidadeBalas

    for jogador in jogadores:
        jogador["vida"] = 1
        jogador["pulo"] = True

    turno = 0

    while sum(j["vida"] > 0 for j in jogadores) > 1 and len(balas) > 0:

        jogadorAtual = jogadores[turno]

        if jogadorAtual["vida"] == 0:
            turno = (turno + 1) % len(jogadores)
            continue

        print("\n" + "=" * 35)
        print(f"RODADA {rodada}!")
        print(f"Vez de: {jogadorAtual['nome']}")

        print("\n1 - Atirar em si mesmo")
        print("2 - Atirar em alguém")

        if jogadorAtual["pulo"]:
            print("3 - Pular vez")

        try:
            decisao = int(input("\nEscolha: "))
        except ValueError:
            print("Digite um número válido!")
            continue

        # Pular vez
        if decisao == 3 and jogadorAtual["pulo"]:

            jogadorAtual["pulo"] = False

            print(f"\n{jogadorAtual['nome']} pulou a vez!")

            rodada += 1
            turno = (turno + 1) % len(jogadores)

            continue

        # Atirar em si mesmo
        elif decisao == 1:

            alvo = jogadorAtual

        # Atirar em alguém
        elif decisao == 2:

            alvos = [
                j for j in jogadores
                if j["vida"] > 0 and j != jogadorAtual
            ]

            if not alvos:
                continue

            print("\nEscolha o alvo:")

            for i, jogador in enumerate(alvos):
                print(f"{i + 1} - {jogador['nome']}")

            try:
                escolha = int(input("Alvo: "))
            except ValueError:
                print("Escolha inválida!")
                continue

            if escolha < 1 or escolha > len(alvos):
                print("Alvo inválido!")
                continue

            alvo = alvos[escolha - 1]

        else:
            print("Ação inválida!")
            continue

        # Sorteio
        resultado = sorteador(balas)

        if resultado == 1:

            print(f"\nBANG! {alvo['nome']} foi eliminado!")

            alvo["vida"] = 0

        else:

            print(f"\nClique! {alvo['nome']} sobreviveu.")

        rodada += 1
        turno = (turno + 1) % len(jogadores)

    # Resultado final
    sobreviventes = [
        j for j in jogadores
        if j["vida"] > 0
    ]

    print("\n" + "=" * 35)
    print("FIM DE JOGO!")

    if len(sobreviventes) == 1:

        print(f"O VENCEDOR É: {sobreviventes[0]['nome']}!")

    elif len(sobreviventes) == 0:

        print("Não houve sobreviventes!")

    else:

        print("As balas acabaram!")

        for jogador in sobreviventes:
            print(f"Sobrevivente: {jogador['nome']}")


# Início do jogo
print("---- JOGUINHO EDUCATIVO ----")

jogador1 = input("Nome do jogador 1: ")
jogador2 = input("Nome do jogador 2: ")

modoDeJogo = jogadoresIniciais()

jogadores = [
    {"nome": jogador1},
    {"nome": jogador2}
]

if modoDeJogo == 2:

    jogador3 = input("Nome do jogador 3: ")

    jogadores.append({"nome": jogador3})


print("\nO jogo é simples!")

if modoDeJogo == 1:

    print("Dentre as 12 balas da arma em sua mão, apenas uma é verdadeira.")
    quantidadeBalas = 1

else:

    print("Dentre as 12 balas da arma em sua mão, duas são verdadeiras.")
    quantidadeBalas = 2


print("\nVocês possuem as seguintes ações:")
print("- Atirar em alguém")
print("- Atirar em si mesmos")
print("- Pular a vez (uma única vez)")

print("\nEstá pronto? Não que isso seja uma escolha, vamos começar!")

iniciarJogo(jogadores, quantidadeBalas)
