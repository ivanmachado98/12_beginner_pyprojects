import random
import string
import sys
from tools import HANGMAN_WORDS, HANGMAN_PICS

PLAYER, MACHINE = "player", "machine"
MAX_LIVES = 7
DEFAULT_SCORE = {PLAYER: 0, MACHINE: 0}
ALPHABET = set(string.ascii_uppercase)


def ask_letter(used_letters):
    while True:
        letter = input("\nGuess the letter: ").upper().strip()
        if letter not in ALPHABET:
            print("⚠️ Invalid letter. Try again!")
        elif letter in used_letters:
            print("❌ You have already used this letter. Please try again!")
        else:
            return letter


def show_score(score):
    print("\n--- FINAL SCORE ---")
    for name, points in score.items():
        print(f"{name}: {points}")


def ask_play_again():
    while True:
        answer = input("\n❔ Do you want to play again?(y/n): ").lower().strip()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("⚠️ Please answer y or n")


def update_score(score, winner):
    score[winner] += 1


def show_instructions(lives):
    print()
    print(
        f"Hello {PLAYER}! Let's play HANGMAN!\n"
        "Guess the secret word and win!\n"
        f"You will have {lives} lives."
    )


def hangman(words, lives):
    word = random.choice(words).upper()
    word_letters = set(word)
    used_letters = set()

    # Getting player letter
    while len(word_letters) > 0 and lives > 0:
        secret_word = [letter if letter in used_letters else '-' for letter in word]

        print(HANGMAN_PICS[lives])
        print(f"\n❤️ Lives: {lives}")
        print("You have used these letters:", ' '.join(sorted(used_letters)))
        print("The secret word is:", ' '.join(secret_word))

        letter = ask_letter(used_letters)
        used_letters.add(letter)
        if letter in word_letters:
            print("✅ Letter guessed!")
            word_letters.remove(letter)
        else:
            print("❌ Wrong letter!")
            lives -= 1

    if word_letters:
        print(HANGMAN_PICS[lives])
        print(f"\nYou have no lives left 😭!, the secret word was {word}")
        return MACHINE
    print(f"\nYou win 😎, the secret word was {word}")
    return PLAYER


if __name__ == '__main__':
    try:
        words = [word.strip() for word in HANGMAN_WORDS if '-' not in word]
        if not words:
            sys.exit("\n🔴 There are no valid words in the list!")
        score = DEFAULT_SCORE.copy()
        show_instructions(MAX_LIVES)
        while True:
            winner = hangman(words, MAX_LIVES)
            update_score(score, winner)
            if not ask_play_again():
                show_score(score)
                break
    except (KeyboardInterrupt, EOFError):
        print()
        show_score(score)
    print("\n❤️ Thanks for playing! ❤️")
