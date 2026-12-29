"""Rock, paper or scissors"""
import random

DEFAULT_OPTIONS = {"r": "🪨", "p": "📄", "s": "✂️"}
DEFAULT_SCORE = {"player": 0, "machine": 0}


def show_score(score, prompt):
    print(f"\n-- {prompt} --")
    for name, points in score.items():
        print(f"{name}: {points}")


def update_score(score, winner):
    score[winner] += 1


def is_win(player, machine):
    # Return True is player win
    # r > s, p > r, s > p
    if (player == "r" and machine == "s") or (player == "p" and machine == "r") \
        or (player == "s" and machine == "p"):
        return True


def get_user_choose(options):
    while True:
        choice = input("You: ").lower().strip()
        if choice in options:
            return choice
        print(f"⚠️ Please answer r(ROCK {options["r"]}), p(PAPER {options["p"]}) or s(SCISSORS {options["s"]})\n")


def show_instructions():
    print(
        "\nHello player! This is ROCK, PAPER or SCISSORS\n"
        "You will play against the machine!\n\n"
        "Your options are:\n"
        " r (ROCK 🪨)\n"
        " p (PAPER 📄)\n"
        " s (SCISSORS ✂️)\n"
        " CTRL+C (QUIT)"
    )


def play(options):
    player = get_user_choose(options)
    machine = random.choice(list(options))

    print(f"\n-- VERSUS ⚔️--")
    print(f"You {options[player]} VS {options[machine]} Machine")

    if player == machine:
        return print("\nTie! ")

    if is_win(player, machine):
        print("You win! 😎")
        return "player"
    print("You lost! 😭")
    return "machine"


if __name__ == "__main__":
    try:
        score = DEFAULT_SCORE.copy()
        show_instructions()
        game_num = 0
        while True:
            game_num += 1
            print(f"\n### GAME {game_num} ###")
            winner = play(DEFAULT_OPTIONS)
            if winner:
                update_score(score, winner)
            show_score(score, prompt="SCORE")
    except (KeyboardInterrupt, EOFError):
        print()
        show_score(score, prompt="FINAL SCORE")
    print("\n❤️ Thanks for playing! ❤️")