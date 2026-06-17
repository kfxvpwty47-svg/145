# Lesson 08 — Project: Number Guessing Game
#
# Complete the three functions below. The game loop in main() is already
# written and will work once your functions are correct.
#
# Check your functions:  python3 check.py 08
# Play the game:         python3 lessons/08-project/exercise.py
# ---------------------------------------------------------------
import random

LOW = 1
HIGH = 100


# TODO 1: Compare the guess to the secret number.
# Return the string "correct" if they're equal,
# "too high" if guess is bigger than secret,
# or "too low" if guess is smaller than secret.
def evaluate_guess(secret, guess):
    if guess == secret:
        return "correct"
    elif guess > secret:
        return "too high"
    else:
        return "too low"


# TODO 2: Decide whether `text` (a string typed by the player) is a valid guess:
# it must be a whole number from LOW to HIGH (1 to 100), inclusive.
# Return True if valid, otherwise False.
# Hint: text.isdigit() is True when text is all digits, e.g. "42".
#       Then convert with int(text) and check it's between LOW and HIGH.
def is_valid_guess(text):
    return text.isdigit() and LOW <= int(text) <= HIGH


# TODO 3: Return a friendly summary message given the number of tries.
# - If tries == 1: return "Incredible! First try!"
# - If tries <= 5: return "Great job! You got it in {tries} tries."
# - Otherwise:     return "You got it in {tries} tries. Keep practicing!"
# (Use an f-string to insert the number, e.g. f"... {tries} ...".)
def play_summary(tries):
    if tries == 1:
        return "Incredible! First try!"
    elif tries <= 5:
        return f"Great job! You got it in {tries} tries."
    else:
        return f"You got it in {tries} tries. Keep practicing!"


# ----- The game loop below is already written. Don't change it. -----
def main():
    secret = random.randint(LOW, HIGH)
    tries = 0
    print(f"I'm thinking of a number between {LOW} and {HIGH}.")
    while True:
        text = input("Your guess: ").strip()
        if not is_valid_guess(text):
            print(f"  Please enter a whole number from {LOW} to {HIGH}.")
            continue
        tries += 1
        result = evaluate_guess(secret, int(text))
        if result == "correct":
            print(play_summary(tries))
            break
        else:
            print(f"  Too {'high' if result == 'too high' else 'low'} — try again.")


if __name__ == "__main__":
    main()
