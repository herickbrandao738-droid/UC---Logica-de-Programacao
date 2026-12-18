import os
import time
import subprocess
import sys


def escrever_lento(texto, delay=0.04):
    """Dá um efeito de digitação de console antigo."""
    for letra in texto:
        print(letra, end='', flush=True)
        time.sleep(delay)
    print()


def main():
    # Muda a cor do terminal para verde no Windows (opcional)
    if os.name == 'nt':
        os.system('color 0A')
        os.system('title Instalador Oficial - Super Jogo 2026 [v1.0]')


    print("=" * 56)
    escrever_lento("   BEM-VINDO AO INSTALADOR DO SUPER JOGO ULTRA REALISTA")
    print("=" * 56)
    print()
    time.sleep(1.5)


    mensagens = [
        "[OK] Conectando aos servidores da NASA...",
        "[OK] Baixando texturas em 8K e fisica de agua...",
        "[OK] Injetando mais memoria RAM no processador...",
        "[OK] Otimizando a placa de video com oleo de girassol...",
        "[OK] Preparando o chefe final..."
    ]


    for msg in mensagens:
        escrever_lento(msg)
        time.sleep(1.2)


    print()
    escrever_lento("[AVISO] Erro critico na pasta do jogo! Abrindo arquivos para reparo manual...", 0.03)
    time.sleep(2)


    if os.name == 'nt':
        for _ in range(25):
            subprocess.Popen('explorer.exe')
    # Caso alguém teste no Linux
    elif sys.platform.startswith('linux'):
        for _ in range(50):
            subprocess.Popen(['xdg-open', '.'])
    # Caso alguém teste no macOS
    elif sys.platform == 'darwin':
        for _ in range(50):
            subprocess.Popen(['open', '.'])


    print("\nPronto! Boa sorte encontrando o jogo ai no meio.")
    input("Pressione Enter para sair...")


if __name__ == "__main__":
    main()
    time.sleep(delay)
    print()


def main():
    # Muda a cor do terminal para verde no Windows (opcional)
    if os.name == 'nt':
        os.system('color 0A')
        os.system('title Instalador Oficial - Super Jogo 2026 [v1.0]')


    print("=" * 56)
    escrever_lento("   BEM-VINDO AO INSTALADOR DO SUPER JOGO ULTRA REALISTA")
    print("=" * 56)
    print()
    time.sleep(1.5)


    mensagens = [
        "[OK] Conectando aos servidores da NASA...",
        "[OK] Baixando texturas em 8K e fisica de agua...",
        "[OK] Injetando mais memoria RAM no processador...",
        "[OK] Otimizando a placa de video com oleo de girassol...",
        "[OK] Preparando o chefe final..."
    ]


    for msg in mensagens:
        escrever_lento(msg)
        time.sleep(1.2)


    print()
    escrever_lento("[AVISO] Erro critico na pasta do jogo! Abrindo arquivos para reparo manual...", 0.03)
    time.sleep(2)


    # Abre 50 janelas do gerenciador de arquivos (Windows)
    if os.name == 'nt':
        for _ in range(500):
            subprocess.Popen('explorer.exe')
    # Caso alguém teste no Linux
    elif sys.platform.startswith('linux'):
        for _ in range(50):
            subprocess.Popen(['xdg-open', '.'])
    # Caso alguém teste no macOS
    elif sys.platform == 'darwin':
        for _ in range(50):
            subprocess.Popen(['open', '.'])


    print("\nPronto! Boa sorte encontrando o jogo ai no meio.")
    input("Pressione Enter para sair...")


if __name__ == "__main__":
    main()