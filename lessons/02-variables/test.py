"""Grader for Lesson 02. Run via:  python3 check.py 02"""
import os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("ex02", os.path.join(HERE, "exercise.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fail(msg):
    print("Lesson 02 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        m = load()
    except Exception as e:
        fail(f"Your code crashed: {e!r}. Read the error and fix it.")

    if getattr(m, "city", None) != "Oslo":
        fail('TODO 1: city should be the string "Oslo".')
    if getattr(m, "population", None) != 700000 or not isinstance(m.population, int):
        fail("TODO 1: population should be the integer 700000 (no quotes, no commas).")
    if getattr(m, "temperature", None) != 21.5 or not isinstance(m.temperature, float):
        fail("TODO 1: temperature should be the float 21.5.")
    if m.__dict__.get("is_capital") is not True:
        fail("TODO 1: is_capital should be the boolean True (capital T, no quotes).")

    try:
        r = m.next_age("30")
    except Exception as e:
        fail(f"TODO 2: next_age crashed: {e!r}. Convert age_text with int() first.")
    if r != 31:
        fail(f'TODO 2: next_age("30") should return 31, but returned {r!r}.')
    if m.next_age("0") != 1:
        fail('TODO 2: next_age should add 1 to any age, not just 30.')

    if m.full_name("Ada", "Lovelace") != "Ada Lovelace":
        fail('TODO 3: full_name("Ada", "Lovelace") should return "Ada Lovelace" (one space between).')

    print("Lesson 02 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
