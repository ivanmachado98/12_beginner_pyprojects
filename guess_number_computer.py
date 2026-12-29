"""The player chooses a random number and the computer will guess it."""
import random

MAX_NUMBER = 10
MAX_ATTEMPTS = 4
DEFAULT_SCORE = {"player": 0, "machine": 0}


def show_score(score):
    print("\n-- SCORE --")
    for name, points in score.items():
        print(f"{name}: {points}")


def update_score(score, name):
    score[name] += 1


def ask_feedback(guess_number):
    while True:
        answer = input(f"\nYour number is {guess_number}?: ").lower().strip()
        if answer in ["h", "l", "c"]:
            return answer
        print("⚠️ Please answer h(high), l(low) or c(correct)")


def ask_yes_no(prompt):
    while True:
        answer = input(f"\n{prompt}(y/n): ").lower().strip()
        if answer in ["y", "n"]:
            return answer == "y"
        print("⚠️ Please answer y(yes) or n(no)")


def show_instructions(max_number, attempts):
    print()
    print(
        f"Hello player! Think of a number between 1 and {max_number} "
        f"and I will guess it. I have {attempts} attempts.\n\n"
        "Tell me:\n"
        " h if the number is too high.\n"
        " l if the number is too low.\n"
        " c if the number is correct."
    )


def guess_game(max_number, attempts):
    low = 1
    high = max_number
    feedback = ''

    while feedback != 'c' and attempts > 0:
        computer_guess = random.randint(low, high)

        if low == high:
            feedback = 'c'
        else:
            feedback = ask_feedback(computer_guess)

        if feedback == 'h':
            high = computer_guess - 1
        elif feedback == 'l':
            low = computer_guess + 1

        if low > high:
            print(f"\n⚠️ Your answers don't add up. Check them and try again!")
            return

        attempts -= 1

    if feedback == 'c':
        print(f"✅ Your number is {computer_guess}! I win 😎")
        return "machine"
    print("❌ Oh no, I lost 😭")
    return "player"


if __name__ == '__main__':
    try:
        show_instructions(MAX_NUMBER, MAX_ATTEMPTS)
        score = DEFAULT_SCORE.copy()
        if ask_yes_no(prompt="Are you ready?"):
            while True:
                winner = guess_game(MAX_NUMBER, MAX_ATTEMPTS)
                if winner:
                    update_score(score, winner)
                if not ask_yes_no(prompt="Do you want to play again?"):
                    show_score(score)
                    break
    except (KeyboardInterrupt, EOFError):
        print()
        show_score(score)
    print("\n❤️ Thank for playing! ❤️")