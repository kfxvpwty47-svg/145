"""Grader for Lesson 06. Run via:  python3 check.py 06"""
import os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("ex06", os.path.join(HERE, "exercise.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fail(msg):
    print("Lesson 06 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        m = load()
    except Exception as e:
        fail(f"Your code crashed: {e!r}. Read the error and fix it.")

    if m.average([2, 4, 6]) != 4.0 or m.average([10, 20]) != 15.0:
        fail("TODO 1: average should return sum(numbers) / len(numbers).")

    if m.largest([3, 9, 2]) != 9 or m.largest([-5, -1, -10]) != -1:
        fail("TODO 2: largest should return the biggest number (try max()).")

    if m.add_item(["a", "b"], "c") != ["a", "b", "c"]:
        fail('TODO 3: add_item(["a","b"], "c") should return ["a", "b", "c"].')
    if m.add_item([], 1) != [1]:
        fail("TODO 3: add_item should append to the list and return it.")

    if m.count_above([10, 20, 30], 15) != 2:
        fail("TODO 4: count_above([10,20,30], 15) should be 2.")
    if m.count_above([1, 2, 3], 100) != 0:
        fail("TODO 4: count_above should count only numbers strictly above threshold.")

    print("Lesson 06 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
