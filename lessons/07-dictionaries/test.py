"""Grader for Lesson 07. Run via:  python3 check.py 07"""
import os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location("ex07", os.path.join(HERE, "exercise.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fail(msg):
    print("Lesson 07 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        m = load()
    except Exception as e:
        fail(f"Your code crashed: {e!r}. Read the error and fix it.")

    if m.make_person("Sam", 30) != {"name": "Sam", "age": 30}:
        fail('TODO 1: make_person("Sam", 30) should return {"name": "Sam", "age": 30}.')

    menu = {"coffee": 3, "tea": 2}
    if m.get_price(menu, "tea") != 2:
        fail("TODO 2: get_price(menu, 'tea') should return 2.")
    if m.get_price(menu, "cola") != 0:
        fail("TODO 2: get_price for a missing item should return 0 (use .get(item, 0)).")

    if m.count_words(["a", "b", "a"]) != {"a": 2, "b": 1}:
        fail('TODO 3: count_words(["a","b","a"]) should return {"a": 2, "b": 1}.')
    if m.count_words([]) != {}:
        fail("TODO 3: count_words([]) should return an empty dict {}.")

    print("Lesson 07 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
