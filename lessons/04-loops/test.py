"""Grader for Lesson 04. Run via:  python3 check.py 04"""
import os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("ex04", os.path.join(HERE, "exercise.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fail(msg):
    print("Lesson 04 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        m = load()
    except Exception as e:
        fail(f"Your code crashed: {e!r}. Read the error and fix it.")

    for n, want in {1: 1, 5: 15, 10: 55, 0: 0}.items():
        if m.sum_to(n) != want:
            fail(f"TODO 1: sum_to({n}) should be {want}, got {m.sum_to(n)}.")

    for text, want in {"hello": 2, "xyz": 0, "aeiou": 5, "Programming": 3}.items():
        # note: keep it simple — only lowercase vowels are required
        got = m.count_vowels(text.lower())
        if got != want:
            fail(f"TODO 2: count_vowels({text.lower()!r}) should be {want}, got {got}.")

    for n, want in {3: [3, 2, 1], 1: [1], 0: [], 5: [5, 4, 3, 2, 1]}.items():
        got = m.countdown(n)
        if got != want:
            fail(f"TODO 3: countdown({n}) should be {want}, got {got}.")

    print("Lesson 04 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
