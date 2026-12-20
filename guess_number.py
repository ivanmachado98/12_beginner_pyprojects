"""The computer choice a random integer number. You will have to guess that number."""
from pathlib import Path
import random
import json
import os

FILE = Path(__file__).with_name("guess_score.json")
MAX_NUMBER = 10
DEFAULT_SCORE = {"player": 0, "machine": 0}


def is_valid_score(data):
    if not isinstance(data, dict):
        return False
    if set(data) != set(DEFAULT_SCORE):
        return False
    return all(type(points) is int and points >= 0 for points in data.values())


def backup_damage_file():
    backup = FILE.with_suffix(".bak")
    try:
        FILE.replace(backup)
        print(f"⚠️ El marcador estaba dañado. Copia guardada en {backup.name}, se empiza desde cero.")
    except OSError as e:
        print(f"‼️ No fue posible respaldar el archivo dañado: {e}")


def load_score():
    try:
        with open(FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        return DEFAULT_SCORE.copy()
    except ValueError:
        data = None
    except OSError as e:
        print(f"‼️ No fue posible leer el marcador: {e}")
        return DEFAULT_SCORE.copy()

    if is_valid_score(data):
        return data

    backup_damage_file()
    return DEFAULT_SCORE.copy()


def save_score(score):
    temp_file = FILE.with_suffix(".tmp") # ruta temporal del archivo original
    try:
        with open(temp_file, 'w', encoding='utf-8') as f:
            json.dump(score, f, indent=4)
            f.flush() # saca datos del buffer a el os
            os.fsync(f.fileno()) # obliga al os a escribir en disco
        temp_file.replace(FILE)
    except (OSError, TypeError) as e:
        print(f"‼️ No fue posible guardar, error: {e}")
        temp_file.unlink(missing_ok=True) # borra el temporal para no dejar basura


def show_score(score):
    print("\n--- SCORE ---")
    for name, points in score.items():
        print(f"{name}: {points}")
    print()


def update_score(winner, score):
    score[winner] += 1


def ask_play_again():
    while True:
        answer = input("\nDo you play again?(y/n): ").lower().strip()
        if answer in ["y", "n"]:
            return answer == "y"
        print("🚨 Please answer y or n")


def guess(x, attempts=4):
    print()
    random_number = random.randint(1, x)
    print(random_number)

    player_guess = 0
    # Pregunta hasta adivinar o perder intentos.
    while player_guess != random_number and attempts > 0:
        try:
            player_guess = int(input(f"Guess a number between 1 and {x} ({attempts} attempts): "))
        except ValueError:
            print("⚠️ Invalid guess! Try again.")
            print()
            continue

        if player_guess < 1 or player_guess > x:
            print(f"🚨 Please enter a number between 1 and {x}")
            print()
            continue

        if player_guess < random_number:
            print("🔽 Too low.")
            print()
        elif player_guess > random_number:
            print("🔼 Too high.")
            print()

        attempts -= 1

    if player_guess == random_number:
        print(f"✅ Yey, congrats. You have guessed the number {random_number} correctly!")
        return "player"
    else:
        print(f"❌ Sorry, you lost. The correct number was {random_number}.")
        return "machine"


if __name__ == '__main__':
    try:
        SCORE_GAME = load_score()
        while True:
            winner = guess(MAX_NUMBER)
            update_score(winner, SCORE_GAME)
            save_score(SCORE_GAME)
            if not ask_play_again():
                show_score(SCORE_GAME)
                print("❤️ Thanks for playing!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n❤️ Thanks for playing!")