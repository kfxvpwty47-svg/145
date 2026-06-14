"""Grader for Lesson 05. Run via:  python3 check.py 05"""
import os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("ex05", os.path.join(HERE, "exercise.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fail(msg):
    print("Lesson 05 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        m = load()
    except Exception as e:
        fail(f"Your code crashed: {e!r}. Read the error and fix it.")

    if m.area_of_rectangle(3, 4) != 12 or m.area_of_rectangle(5, 2) != 10:
        fail("TODO 1: area_of_rectangle should RETURN width * height (did you use return?).")

    for w, want in {"racecar": True, "hello": False, "a": True, "noon": True, "abc": False}.items():
        if m.is_palindrome(w) != want:
            fail(f"TODO 2: is_palindrome({w!r}) should be {want}.")

    if m.greet("Sam") != "Hello, Sam":
        fail('TODO 3: greet("Sam") should return "Hello, Sam".')
    if m.greet("Sam", "Hi") != "Hi, Sam":
        fail('TODO 3: greet("Sam", "Hi") should return "Hi, Sam" (use the greeting parameter).')

    if m.apply_discount(100, 20) != 80.0:
        fail("TODO 4: apply_discount(100, 20) should return 80.0.")
    if m.apply_discount(50, 0) != 50.0:
        fail("TODO 4: apply_discount(50, 0) should return 50.0 (no discount).")

    print("Lesson 05 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
