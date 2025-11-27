import random
import os
import sys
from typing import Tuple

CHOICES = {"pedra": 0, "papel": 1, "tesoura": 2}
CHOICES_LIST = list(CHOICES.keys())

def clear_screen():
    # Limpa a tela para Windows e Unix
    os.system("cls" if os.name == "nt" else "clear")

def get_user_choice() -> str:
    while True:
        choice = input("Escolha (pedra/papel/tesoura) ou 'sair' para encerrar: ").strip().lower()
        if choice == "sair":
            return "sair"
        if choice in CHOICES:
            return choice
        print("Entrada inválida — digite 'pedra', 'papel' ou 'tesoura'.")

def get_computer_choice() -> str:
    return random.choice(CHOICES_LIST)

def decide_round(player: str, computer: str) -> int:
    # retorna 1 se jogador vence, -1 se computador vence, 0 empate
    p = CHOICES[player]
    c = CHOICES[computer]
    if p == c:
        return 0
    # regra: (p - c) % 3 == 1 -> player wins
    return 1 if (p - c) % 3 == 1 else -1

def play_round() -> Tuple[int, int, bool]:
    user = get_user_choice()
    if user == "sair":
        return 0, 0, True  # sinaliza saída
    comp = get_computer_choice()
    result = decide_round(user, comp)
    if result == 1:
        print(f"Você escolheu {user}. Computador escolheu {comp}. Você **ganhou** esta rodada! 🎉")
        return 1, 0, False
    elif result == -1:
        print(f"Você escolheu {user}. Computador escolheu {comp}. Você **perdeu** esta rodada. 😕")
        return 0, 1, False
    else:
        print(f"Você escolheu {user}. Computador escolheu {comp}. **Empate**.")
        return 0, 0, False

def ask_best_of() -> int:
    while True:
        val = input("Melhor de quantas rodadas? (ex: 3) ou ENTER para melhor de 3: ").strip()
        if val == "":
            return 3
        if val.isdigit() and int(val) > 0 and int(val) % 2 == 1:
            return int(val)
        print("Digite um número ímpar positivo (ex: 3, 5, 7) ou deixe vazio para padrão 3.")

def main():
    clear_screen()
    print("=== Pedra, Papel e Tesoura ===")
    print("Regras: pedra vence tesoura, tesoura vence papel, papel vence pedra.")
    while True:
        best_of = ask_best_of()
        rounds_needed = (best_of // 2) + 1
        user_score = 0
        comp_score = 0
        round_number = 0
        print(f"Começando melhor de {best_of}. Quem fizer {rounds_needed} vitórias primeiro vence.")
        input("Pressione Enter para iniciar...")
        clear_screen()

        while user_score < rounds_needed and comp_score < rounds_needed:
            round_number += 1
            print(f"Rodada {round_number} — Placar: Você {user_score} x {comp_score} PC")
            u, c, want_exit = play_round()
            if want_exit:
                print("Saindo do jogo. Até mais!")
                sys.exit(0)
            user_score += u
            comp_score += c
            print()  # linha em branco

        print(f"Placar final: Você {user_score} x {comp_score} PC")
        if user_score > comp_score:
            print("Parabéns — você venceu a partida! 🏆")
        else:
            print("O computador venceu a partida. Boa tentativa! 💪")

        again = input("Jogar novamente? (s/n): ").strip().lower()
        if again not in ("s", "sim", "y", "yes"):
            print("Obrigado por jogar — até a próxima!")
            break
        clear_screen()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nJogo interrompido. Tchau!")