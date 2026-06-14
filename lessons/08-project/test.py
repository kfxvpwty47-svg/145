"""Grader for Lesson 08. Run via:  python3 check.py 08"""
import os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("ex08", os.path.join(HERE, "exercise.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fail(msg):
    print("Lesson 08 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        m = load()
    except Exception as e:
        fail(f"Your code crashed: {e!r}. Read the error and fix it.")

    if m.evaluate_guess(50, 50) != "correct":
        fail('TODO 1: evaluate_guess(50, 50) should return "correct".')
    if m.evaluate_guess(50, 80) != "too high":
        fail('TODO 1: evaluate_guess(50, 80) should return "too high".')
    if m.evaluate_guess(50, 20) != "too low":
        fail('TODO 1: evaluate_guess(50, 20) should return "too low".')

    valids = {"1": True, "100": True, "42": True,
              "0": False, "101": False, "abc": False, "": False, "-5": False}
    for text, want in valids.items():
        got = m.is_valid_guess(text)
        if got != want:
            fail(f"TODO 2: is_valid_guess({text!r}) should be {want}, got {got}.")

    if m.play_summary(1) != "Incredible! First try!":
        fail('TODO 3: play_summary(1) should be "Incredible! First try!".')
    if m.play_summary(4) != "Great job! You got it in 4 tries.":
        fail('TODO 3: play_summary(4) should be "Great job! You got it in 4 tries.".')
    if m.play_summary(9) != "You got it in 9 tries. Keep practicing!":
        fail('TODO 3: play_summary(9) should be "You got it in 9 tries. Keep practicing!".')

    print("Lesson 08 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
