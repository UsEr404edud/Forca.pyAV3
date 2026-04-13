import random
import os

def escolher_palavra():
    print("\nTemas: 1-Animais | 2-Carros | 3-Jogos")
    op = input("Escolha: ")
    arquivos = {"1": "animais.txt", "2": "carros.txt", "3": "jogos.txt"}
    
    nome = arquivos.get(op, "animais.txt")
    if os.path.exists(nome):
        with open(nome, "r") as f:
            return random.choice(f.readlines()).strip().upper()
    return "PYTHON"

def jogar_forca():
    palavra = escolher_palavra()
    acertos = ["_" for _ in palavra]
    erros = 0

    while "_" in acertos and erros < 6:
        print(f"\n{' '.join(acertos)} | Erros: {erros}/6")
        chute = input("Letra: ").upper()

        if chute in palavra:
            for i, letra in enumerate(palavra):
                if letra == chute: acertos[i] = chute
        else:
            erros += 1

    print(f"\n{'Venceu!' if '_' not in acertos else 'Perdeu!'} A palavra era: {palavra}")

def adivinhacao():
    num, chutes = random.randint(1, 100), 0
    while True:
        valor = int(input("Chute (1-100): "))
        chutes += 1
        if valor == num: break
        print("Maior" if valor < num else "Menor")
    print(f"Acertou em {chutes} vezes!")

# Menu Principal (Laço Infinito)
while True:
    print("\n--- MENU ---")
    print("1-Forca | 2-Adivinhação | 3-Sair")
    menu = input("Opção: ")
    
    if menu == "1": jogar_forca()
    elif menu == "2": adivinhacao()
    elif menu == "3": break
    else: print("Inválido")