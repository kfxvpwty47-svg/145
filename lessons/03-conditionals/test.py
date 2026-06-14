"""Grader for Lesson 03. Run via:  python3 check.py 03"""
import os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("ex03", os.path.join(HERE, "exercise.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fail(msg):
    print("Lesson 03 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        m = load()
    except Exception as e:
        fail(f"Your code crashed: {e!r}. Read the error and fix it.")

    cases = {100: "A", 90: "A", 89: "B", 80: "B", 79: "C", 70: "C", 69: "F", 0: "F"}
    for score, want in cases.items():
        got = m.grade_for(score)
        if got != want:
            fail(f"TODO 1: grade_for({score}) should be {want!r}, got {got!r}.")

    for n, want in {0: True, 2: True, 7: False, 10: True, 11: False}.items():
        if m.is_even(n) != want:
            fail(f"TODO 2: is_even({n}) should be {want}. Use n % 2 == 0.")

    ride = [(125, False, True), (110, True, True), (110, False, False),
            (100, True, True), (99, True, False), (120, False, True)]
    for h, adult, want in ride:
        got = m.can_ride(h, adult)
        if got != want:
            fail(f"TODO 3: can_ride({h}, {adult}) should be {want}, got {got}.")

    print("Lesson 03 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
